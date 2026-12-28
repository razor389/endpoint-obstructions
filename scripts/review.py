#!/usr/bin/env python3
"""Freeze explicit review inputs and audit claim review/dependency evidence."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
STATES = {"pending", "review_pass", "changes_requested", "correction_verified",
          "not_applicable"}
POSITIVE = {"review_pass", "correction_verified"}
ROLES = {"identity", "necessary_for_argument", "sufficient", "source", "statement",
         "convenience_strengthening", "diagnostic", "target"}
SUPPLIERS = {"scalar_energy", "characteristic_flux", "phase_geometry",
             "additional_assumption", "scalar_identity"}
SUPPLY = {"proved_in_candidate", "assumed", "missing", "established_source"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def local(root: Path, name: str) -> Path:
    """Reject absolute, escaping and noncanonical paths, including symlinks out."""
    if not isinstance(name, str) or not name or "\\" in name:
        raise ValueError(f"Invalid relative path: {name!r}")
    relative = Path(name)
    if relative.is_absolute() or ":" in name or ".." in relative.parts:
        raise ValueError(f"Path outside repository: {name}")
    result = (root / relative).resolve()
    if not result.is_relative_to(root.resolve()) or result == root.resolve():
        raise ValueError(f"Path outside repository: {name}")
    return result


def load_ledger(root: Path) -> dict:
    return json.loads((root / "notes/claim_ledger.json").read_text(encoding="utf-8"))


def records(ledger: dict) -> tuple[dict, dict]:
    return ({c["id"]: c for c in ledger["claims"]},
            ledger.get("review_tracking", {}).get("claims", {}))


def fingerprint(root: Path, ledger: dict, claim_id: str, active=()) -> str:
    claims, audits = records(ledger)
    if claim_id in active:
        raise ValueError("Proof dependency cycle: " + " -> ".join((*active, claim_id)))
    if claim_id not in claims:
        raise ValueError(f"Unknown proof dependency: {claim_id}")
    claim = claims[claim_id]
    audit = audits.get(claim_id, {})
    inputs = sorted(set([claim["file"], *audit.get("input_files", [])]))
    contract = {key: audit.get(key) for key in
                ("dependencies", "dependency_scope", "bootstrap_inputs",
                 "hypotheses", "estimate_role")}
    payload = {
        "claim": {key: claim.get(key) for key in
                  ("id", "status", "claim", "file", "labels", "manuscript", "combined_manuscript")},
        "contract": contract,
        "files": {name: digest(local(root, name).read_bytes()) for name in inputs},
        "dependencies": {dep: fingerprint(root, ledger, dep, (*active, claim_id))
                         for dep in sorted(audit.get("dependencies") or [])},
    }
    return digest(canonical(payload))


def closure_files(ledger: dict, claim_id: str, active=()) -> set[str]:
    claims, audits = records(ledger)
    if claim_id in active:
        raise ValueError("Proof dependency cycle")
    claim, audit = claims[claim_id], audits.get(claim_id, {})
    files = {claim["file"], *audit.get("input_files", [])}
    for dep in audit.get("dependencies") or []:
        files.update(closure_files(ledger, dep, (*active, claim_id)))
    return files


def freeze(root: Path, name: str, question: str, files: list[str],
           claim_ids: list[str], kind="proof-review") -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        raise ValueError("Packet name must use lowercase letters, digits and hyphens")
    target = local(root, f"reviews/{name}")
    if target.exists():
        raise ValueError(f"Refusing to overwrite frozen packet: {name}")
    ledger = load_ledger(root)
    # Read and validate all inputs before creating the packet.
    blobs = {p: local(root, p).read_bytes() for p in sorted(set(files))}
    for path, blob in blobs.items():
        if path.endswith('/SKILL.md'):
            support = set(re.findall(r'(?:templates|docs)/[A-Za-z0-9_./-]+\.md',
                                     blob.decode('utf-8')))
            missing = support - blobs.keys()
            if missing:
                raise ValueError(f'Packet lacks skill support for {path}: {sorted(missing)}')
    question_bytes = local(root, question).read_bytes()
    claims, audits = records(ledger)
    snapshots = {}
    pending = list(claim_ids)
    selected = set()
    while pending:
        cid = pending.pop()
        if cid in selected:
            continue
        if cid not in claims:
            raise ValueError(f"Unknown claim: {cid}")
        selected.add(cid)
        pending.extend(audits.get(cid, {}).get("dependencies") or [])
    if kind == "blind-derivation" and selected:
        raise ValueError("Blind packets must omit claim snapshots; supply only raw question/inputs")
    for cid in sorted(selected):
        required = closure_files(ledger, cid)
        if not required.issubset(blobs):
            raise ValueError(f"Packet lacks {cid} inputs: {sorted(required - blobs.keys())}")
        snapshots[cid] = {
            "fingerprint": fingerprint(root, ledger, cid),
            "claim": {key: value for key, value in claims[cid].items()
                      if key not in {"review", "owner"}},
            "audit": {key: value for key, value in audits.get(cid, {}).items()
                      if key not in {"state", "evidence"}},
        }
    target.mkdir(parents=True)
    for path, blob in blobs.items():
        destination = local(target / "inputs", path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(blob)
    (target / "question.md").write_bytes(question_bytes)
    manifest = {
        "schema_version": 1, "kind": kind,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "question_sha256": digest(question_bytes),
        "inputs": {p: digest(blob) for p, blob in blobs.items()},
        "claims": snapshots,
    }
    (target / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n",
                                          encoding="utf-8")
    return target


def packet_errors(root: Path, packet_name: str) -> list[str]:
    path = local(root, packet_name)
    manifest = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
    errors = []
    if digest((path / "question.md").read_bytes()) != manifest["question_sha256"]:
        errors.append(f"Changed frozen question: {packet_name}")
    for name, expected in manifest["inputs"].items():
        if digest(local(path / "inputs", name).read_bytes()) != expected:
            errors.append(f"Changed frozen input: {packet_name}/{name}")
    # Recompute frozen fingerprints from the sealed claim contracts. Every
    # transitive dependency snapshot is required for evidence-bearing packets.
    snapshots = manifest["claims"]
    frozen = {"claims": [s["claim"] for s in snapshots.values()],
              "review_tracking": {"claims": {cid: s["audit"]
                                               for cid, s in snapshots.items()}}}
    for cid, snap in snapshots.items():
        actual = fingerprint(path / "inputs", frozen, cid)
        if actual != snap["fingerprint"]:
            errors.append(f"Changed frozen claim contract: {packet_name}/{cid}")
    return errors


def validate(root: Path, ledger: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    claims, audits = records(ledger)
    if len(claims) != len(ledger['claims']):
        errors.append('Duplicate mathematical claim IDs')
    tracking = ledger.get("review_tracking", {})
    if tracking.get("schema_version") != 1 or tracking.get("default_state") != "legacy_untracked":
        errors.append("Missing or unsupported review_tracking schema/default")
    preservation = tracking.get('preservation')
    if preservation:
        if preservation.get('status') not in {'active', 'historical'}:
            errors.append('Invalid preservation snapshot status')
        elif preservation['status'] == 'active':
            try:
                errors.extend(preservation_errors(root, preservation['manifest']))
            except (ValueError, KeyError, TypeError, OSError) as exc:
                errors.append(f'Preservation snapshot: {exc}')
    checked_packets = set()
    for cid, audit in audits.items():
        try:
            if cid not in claims:
                raise ValueError(f"Review tracking has unknown claim {cid}")
            if audit.get("state") not in STATES:
                raise ValueError(f"{cid}: invalid review state")
            deps = audit.get("dependencies")
            if deps is not None and (not isinstance(deps, list) or
                                     any(not isinstance(d, str) for d in deps) or
                                     len(deps) != len(set(deps))):
                raise ValueError(f"{cid}: invalid dependencies")
            if audit.get("dependency_scope") not in {"unmapped", "partial", "complete"}:
                raise ValueError(f"{cid}: invalid dependency scope")
            if (deps is None) != (audit["dependency_scope"] == "unmapped"):
                raise ValueError(f"{cid}: unmapped dependencies must be null")
            if audit.get("estimate_role") not in ROLES:
                raise ValueError(f"{cid}: invalid estimate role")
            for key in ("bootstrap_inputs", "hypotheses", "input_files", "evidence"):
                if not isinstance(audit.get(key), list):
                    raise ValueError(f"{cid}: {key} must be a list")
            for hypothesis in audit["hypotheses"]:
                if (not hypothesis.get("statement") or
                    hypothesis.get("supplier") not in SUPPLIERS or
                    hypothesis.get("status") not in SUPPLY):
                    raise ValueError(f"{cid}: invalid hypothesis supplier/status")
            current = fingerprint(root, ledger, cid)
            current_outcomes = []
            prior_reports = set()
            for item in audit["evidence"]:
                if item.get("outcome") not in {"review_pass", "changes_requested", "correction_verified"}:
                    raise ValueError(f"{cid}: invalid evidence outcome")
                if not item.get("scope"):
                    raise ValueError(f"{cid}: evidence lacks scope")
                if item["outcome"] == "correction_verified":
                    corrects = item.get("corrects", [])
                    if not corrects or not set(corrects).issubset(prior_reports):
                        raise ValueError(f"{cid}: correction must reference preserved earlier reports")
                report = local(root, item["report"])
                if digest(report.read_bytes()) != item["report_sha256"]:
                    raise ValueError(f"{cid}: report hash changed: {item['report']}")
                packet = item["packet"]
                if packet not in checked_packets:
                    errors.extend(packet_errors(root, packet))
                    checked_packets.add(packet)
                manifest = json.loads((local(root, packet) / "manifest.json").read_text(encoding="utf-8"))
                if manifest["claims"][cid]["fingerprint"] != item["fingerprint"]:
                    raise ValueError(f"{cid}: evidence does not match frozen packet")
                if current != item["fingerprint"]:
                    warnings.append(f"{cid}: stale {item['outcome']} evidence: {item['report']}")
                else:
                    current_outcomes.append(item["outcome"])
                prior_reports.add(item["report"])
            if audit["state"] in POSITIVE and (
                    not current_outcomes or current_outcomes[-1] != audit["state"]):
                errors.append(f"{cid}: positive review state lacks current positive evidence")
            if audit["dependency_scope"] != "complete":
                warnings.append(f"{cid}: proof dependency mapping is {audit['dependency_scope']}")
        except (ValueError, KeyError, TypeError, OSError) as exc:
            errors.append(f"{cid}: {exc}")
    return errors, warnings


def preservation_errors(root: Path, name: str) -> list[str]:
    manifest = json.loads(local(root, name).read_text(encoding='utf-8'))
    errors = []
    for path, expected in manifest['files'].items():
        try:
            if digest(local(root, path).read_bytes()) != expected:
                errors.append(f'Changed protected artifact: {path}')
        except OSError:
            errors.append(f'Missing protected artifact: {path}')
    return errors


def summary(ledger: dict) -> str:
    claims, audits = records(ledger)
    rows = ["| Task | Claim | Kind | Review | Dependencies mapped | TeX labels |",
            "|---|---|---|---|---|---|"]
    for cid, audit in audits.items():
        c = claims[cid]
        rows.append(f"| {c['assignment']} | {cid} | {c['status']} | {audit['state']} | "
                    f"{audit['dependency_scope']} | {', '.join(c['labels'])} |")
    return "\n".join(rows)


def prepare(root: Path, task: str, name: str) -> Path:
    """Freeze just the assignment, its manuscript inputs and the referee instructions."""
    if not re.fullmatch(r'0[1-9]', task):
        raise ValueError('Choose a proof or source assignment from 01 through 09')
    question, = sorted((root/'agents').glob(f'{task}-*.md'))
    ledger = load_ledger(root)
    ids = [c['id'] for c in ledger['claims'] if c.get('assignment') == task]
    if not ids:
        raise ValueError(f'No claims for task {task}')
    inputs = {'agents/REVIEW_TEMPLATE.md', '.agents/skills/eo-referee/SKILL.md'}
    if task == '09':
        inputs.add('.agents/skills/eo-source-audit/SKILL.md')
    for cid in ids:
        inputs.update(closure_files(ledger, cid))
    return freeze(root, name, question.relative_to(root).as_posix(), sorted(inputs), ids)


def record(root: Path, name: str, ids: list[str], outcome: str, scope: str,
           corrects: list[str]) -> None:
    """Associate an existing, unmodified report with the claims actually reviewed."""
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name):
        raise ValueError('Expected a packet name')
    packet = f'reviews/{name}'
    folder = local(root, packet)
    report = f'{packet}/report.md'
    content = local(root, report).read_bytes()
    if not content.strip() or not scope.strip() or not ids or len(set(ids)) != len(ids):
        raise ValueError('Provide a report, scope and distinct claim IDs')
    errors = packet_errors(root, packet)
    if errors:
        raise ValueError('\n'.join(errors))
    manifest = json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
    ledger = load_ledger(root)
    _, audits = records(ledger)
    for cid in ids:
        fpr = manifest['claims'][cid]['fingerprint']
        if fpr != fingerprint(root, ledger, cid):
            raise ValueError(f'{cid}: stale packet. Preserve this report and request a current review.')
        audit = audits[cid]
        if any(e['report'] == report for e in audit['evidence']):
            raise ValueError(f'{cid}: report already recorded')
        item = {'packet': packet, 'fingerprint': fpr, 'report': report,
                'report_sha256': digest(content), 'outcome': outcome, 'scope': scope}
        if outcome == 'correction_verified':
            item['corrects'] = corrects
        elif corrects:
            raise ValueError('--corrects is only for correction checks')
        audit['evidence'].append(item)
        audit['state'] = outcome
    errors, _ = validate(root, ledger)
    if errors:
        raise ValueError('\n'.join(errors))
    path = root/'notes/claim_ledger.json'
    tmp = path.with_suffix('.tmp')
    with tmp.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write('\n')
    tmp.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    sub.add_parser("summary")
    prep = sub.add_parser('prepare', help='Freeze one numbered assignment')
    prep.add_argument('task')
    prep.add_argument('name')
    save = sub.add_parser('record', help='Record the packet report for the named claims')
    save.add_argument('name')
    save.add_argument('--claims', nargs='+', required=True)
    save.add_argument('--scope', required=True)
    save.add_argument('--outcome', choices=('review_pass', 'changes_requested', 'correction_verified'), required=True)
    save.add_argument('--corrects', nargs='+', default=[])
    preservation = sub.add_parser("preserve-check")
    preservation.add_argument("manifest")
    packet = sub.add_parser("freeze")
    packet.add_argument("--name", required=True)
    packet.add_argument("--question", required=True)
    packet.add_argument("--files", nargs="+", required=True)
    packet.add_argument("--claims", nargs="*", default=[])
    packet.add_argument("--kind", choices=("proof-review", "blind-derivation"), default="proof-review")
    args = parser.parse_args()
    try:
        if args.command == 'prepare':
            print(prepare(ROOT, args.task, args.name))
        elif args.command == 'record':
            record(ROOT, args.name, args.claims, args.outcome, args.scope, args.corrects)
            print('Recorded', args.outcome, 'for', ', '.join(args.claims))
        elif args.command == "freeze":
            print(freeze(ROOT, args.name, args.question, args.files, args.claims, args.kind))
        elif args.command == "summary":
            print(summary(load_ledger(ROOT)))
        elif args.command == "preserve-check":
            errors = preservation_errors(ROOT, args.manifest)
            print(json.dumps({'status': 'failed' if errors else 'passed', 'errors': errors}, indent=2))
            return 1 if errors else 0
        else:
            errors, warnings = validate(ROOT, load_ledger(ROOT))
            print(json.dumps({"status": "failed" if errors else "passed",
                              "errors": errors, "warnings": warnings}, indent=2))
            return 1 if errors else 0
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
