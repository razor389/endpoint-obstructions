#!/usr/bin/env python3
"""Local tools for the combined paper. No network or task database required."""
from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
import json
import os
import re
import shutil
import subprocess
import sys
from zipfile import ZipFile, ZIP_DEFLATED

import review

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'build'
JOB = 'endpoint-obstructions'
SOURCE = f'papers/{JOB}.tex'
CHECKS = ('combined_preservation', 'background_transfer', 'construction_review',
          'proper_obstruction', 'derivative_obstruction', 'null_families',
          'import_integration', 'review_workflow')


def read(path):
    return path.read_text(encoding='utf-8', errors='replace')


def paper_files():
    """Traverse the actual input tree, keeping the review packet independent of the archive."""
    files = {}
    def visit(name):
        if name in files:
            raise ValueError(f'Repeated input or cycle: {name}')
        path = review.local(ROOT, name)
        if not path.is_relative_to(ROOT / 'papers'):
            raise ValueError(f'Expected a live manuscript input: {name}')
        body = re.sub(r'(?<!\\)%.*', '', read(path))
        files[name] = body
        for item in re.findall(r'\\(?:input|include)\{([^}]+)\}', body):
            visit(item if item.endswith('.tex') else item + '.tex')
    visit(SOURCE)
    return files


def audit():
    ledger = review.load_ledger(ROOT)
    errors, warnings = review.validate(ROOT, ledger)
    incoming = ledger.get('incoming_review')
    if incoming:
        report = review.local(ROOT, incoming['file'])
        if not report.is_file() or review.digest(report.read_bytes()) != incoming['sha256']:
            print('Prior review missing or changed. Check provenance before relying on its findings.')
        if not review.local(ROOT, incoming['intake']).is_file():
            errors.append('Missing review intake note')
    for path in sorted((ROOT / 'reviews').glob('*/manifest.json')):
        errors.extend(review.packet_errors(ROOT, path.parent.relative_to(ROOT).as_posix()))
    files = paper_files()
    body = '\n'.join(files.values())
    labels = Counter(re.findall(r'\\label\{([^}]+)\}', body))
    for key, count in labels.items():
        if count > 1:
            errors.append(f'Duplicate label {key}')
    for group in re.findall(r'\\(?:ref|eqref|cref|Cref|pageref)\{([^}]+)\}', body):
        for key in group.split(','):
            if key.strip() not in labels:
                errors.append(f'Missing label {key}')
    cited = {key.strip() for group in re.findall(r'\\(?:\w*?cite)(?:\[[^\]]*\])*\{([^}]+)\}', body)
             for key in group.split(',')}
    bibfiles = re.findall(r'\\addbibresource\{([^}]+)\}', body)
    entries = Counter(key for name in bibfiles
                      for key in re.findall(r'@\w+\s*\{\s*([^,\s]+),', read(review.local(ROOT, name))))
    sources = json.loads(read(ROOT / 'references/manifest.json'))
    known = {s['key'] for s in sources['references'] + sources['combined_references']}
    for key in sorted(cited):
        if entries[key] != 1 or key not in known:
            errors.append(f'Check bibliography and manifest for {key}')
    claims, audits = review.records(ledger)
    if claims.keys() != audits.keys():
        errors.append('Live claim and review IDs differ')
    for cid, c in claims.items():
        if c['status'] not in ledger['statuses'] or c['file'] not in files:
            errors.append(f'Check status or manuscript path for {cid}')
        if any(label not in labels for label in c['labels']):
            errors.append(f'Check TeX labels for {cid}')
        if len(list((ROOT / 'agents').glob(c['assignment'] + '-*.md'))) != 1:
            errors.append(f'Check assignment for {cid}')
    if errors:
        raise ValueError('\n'.join(errors))
    print(f'{len(files)} TeX files, {len(labels)} labels, {len(cited)} cited works, '
          f'{len(claims)} claims. Archive and packet integrity OK.')
    gaps = [warning for warning in warnings if 'proof dependency mapping' in warning]
    if gaps:
        print(f'{len(gaps)} dependency maps are partial or unmapped. See python scripts/review.py summary.')
    for warning in warnings:
        if warning not in gaps:
            print(warning)
    original = ROOT / 'archive/original'
    changed = [n for n in files if not (original / n).exists()
               or (ROOT / n).read_bytes() != (original / n).read_bytes()]
    removed = [p.relative_to(original).as_posix() for p in (original / 'papers/combined').glob('*.tex')
               if p.relative_to(original).as_posix() not in files]
    print('TeX changes from the archived paper:', ', '.join(changed + removed) or 'none')


def check():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise RuntimeError('Run checks with Python assertions enabled.')
    BUILD.mkdir(exist_ok=True)
    audit()
    for script in CHECKS:
        print(f'Checking {script}', flush=True)
        subprocess.run([sys.executable, '-X', 'utf8', f'checks/{script}.py'], cwd=ROOT, check=True)


def run(command, log):
    with log.open('wb') as dest:
        result = subprocess.run(command, cwd=ROOT, stdout=dest, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f'{log.name}\n' + '\n'.join(read(log).splitlines()[-35:]))


def pdf():
    for exe in ('pdflatex', 'biber'):
        if not shutil.which(exe):
            raise RuntimeError(f'Missing {exe} on PATH')
    BUILD.mkdir(exist_ok=True)
    latex = ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error',
             '-file-line-error', '-output-directory=build', SOURCE]
    run(latex, BUILD / 'pass-1.txt')
    run(['biber', '--input-directory', 'build', '--output-directory', 'build', JOB],
        BUILD / 'biber.txt')
    rerun = r'Label\(s\) may have changed|Rerun to get |Please rerun LaTeX|Please \(re\)run'
    for i in range(2, 7):
        run(latex, BUILD / f'pass-{i}.txt')
        log = read(BUILD / f'{JOB}.log')
        if i >= 3 and not re.search(rerun, log):
            break
    # The manuscript has no EPS figures. Keep shell escape off.
    disabled = 'Package epstopdf Warning: Shell escape feature is not enabled.'
    issues = [line for line in log.splitlines()
              if line != disabled and re.search(
                  r'Warning:|Overfull \\[hv]box|^! |undefined references|multiply defined|' + rerun, line)]
    issues.extend(line for line in read(BUILD / f'{JOB}.blg').splitlines()
                  if re.search(r'\b(?:WARN|ERROR)\b', line))
    if issues:
        raise RuntimeError('Inspect final TeX and Biber logs\n' + '\n'.join(issues))
    pages = re.search(r'Output written on .+?\((\d+) pages?', log, re.S)
    if not pages:
        raise RuntimeError('Cannot confirm PDF output in final log')
    output = BUILD / f'{JOB}.pdf'
    print(f'Built build/{output.name}, {pages.group(1)} pages. TeX and Biber checks passed.')
    if disabled in log:
        print(disabled)
    return output


def bundle():
    """Only the reader questions and a newly compiled PDF may leave the working set."""
    audit()
    paper = pdf()
    target = BUILD / 'specialist-review.zip'
    with ZipFile(target, 'w', compression=ZIP_DEFLATED) as z:
        z.write(paper, paper.name)
        z.write(ROOT / 'SPECIALIST.md', 'questions.md')
    print(f'Local draft only: build/{target.name}')


def main():
    actions = {'check': check, 'audit': audit, 'pdf': pdf, 'bundle': bundle}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=actions)
    args = parser.parse_args()
    try:
        actions[args.command]()
    except (OSError, KeyError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))


if __name__ == '__main__':
    main()
