# Reviewing a version of the paper

The smallest useful review is one falsifiable implication. The assignments
in [the queue](../STATUS.md) suggest related claims. Split a group when
needed. There is no automatic task runner.

## Choose a text

Use `python scripts/review.py summary` for the ID, assignment, TeX label
and review state. The [ledger](../notes/claim_ledger.json) is an index.
The exact mathematical statement lives in the cited TeX. An inherited
classification such as `identity` or `established_source` does not record
a fresh review.

The comparison packet is already frozen. To prepare a different version,
choose an unused name and run, for example,

```powershell
python scripts/review.py prepare 02 02-covariant-v1
python scripts/dev.py audit
```

This copies the question, referee skill, template, relevant manuscript inputs
and available proof dependencies to reviews/02-covariant-v1/. Each claim
has a fingerprint of its statement, labels, inputs, assumptions and mapped
dependencies. Review text and outcomes are excluded. Packets are reading
extracts. Use the working tree to compile the whole document.

Check that the packet contains the needed inputs. Dependency mapping begins
partial or unmapped. Add missing suppliers and file paths to the ledger
before preparing another version. Use the low-level `freeze --help` option
for a custom question. For a blind derivation include just definitions and
a neutral question, use `--kind blind-derivation` and omit claims, the
answer and prior reports. The tool cannot detect a leading question.

Assignment 11 is a standalone blind question about classical competitors.
The supplied c2-cap-v1 packet has no candidate or claim snapshots. Preserve
the derivation separately and check its applicability to EO05 in assignment
05. A blind calculation cannot establish a pass for a proof it never saw.
The six-page report in docs/ was received outside this packet workflow.
Its findings are indexed in the review intake. Keep it separate from the
new referee reports and do not supply it to a blind reader.

## Read and report

Give a fresh reader the packet question and inputs only. For source work,
also supply the exact primary edition where available. The historical
reading log is evidence about prior access. A new primary-text check
requires the source itself. The optional original Lindblad scan remains
at the source-project location recorded in references/manifest.json.

Use the [report template](../agents/REVIEW_TEMPLATE.md). State the exact
role and scope, including any assumption about earlier lemmas. A fresh
context reduces anchoring. Independence and specialist expertise require
their own assessment. The reader returns a report without editing files.

## Preserve and resolve

The integrator saves the original response verbatim as
`reviews/<packet>/report.md`. Keep the response separate from the author's
assessment and any proposed proof repair. Use `record` once for each
group of IDs with the same outcome and scope. The following is an example
only, applicable if a real report raises that objection.

```powershell
python scripts/review.py record 01-comparison-v1 --claims EO01 --outcome changes_requested --scope "Lemma 8.2, lateral flux sign"
```

The command checks the packet and hashes the existing report. It updates
only the named claims. A scoped `review_pass` does not pass the dependencies.
Leave skipped claims pending. A report received after edits remains valuable.
Keep it with its original packet, record its effect in STATUS.md, and seek
a current check before using it as positive evidence.

For an objection, record the affected claims and blocker in STATUS.md.
Reproduce the disputed calculation in a note. For a supported change,
edit the live TeX, update the ledger and record the revised assumption or
calculation in notes/decisions.md. Inspect `python scripts/review.py check`.
If an earlier positive review has become stale, change its current state
to `pending` while retaining the old evidence. Never replace a frozen hash.

Prepare a fresh version with a question that names the changed step and
earlier report. Include prior objections explicitly for a correction check.
After verification, use `--outcome correction_verified` together with
`--corrects reviews/01-comparison-v1/report.md` or the actual earlier paths.
A check of a correction applies only to the specified step. Track unresolved
objections separately. The author decides whether to accept any change.

## Check the handoff

* Run `python scripts/dev.py check`. Inspect partial dependencies and any
  stale reviews. Confirm that live differences from the original proofs
  match the recorded edits.
* After TeX changes run `python scripts/dev.py pdf`. Inspect changed pages,
  references, bookmarks and bibliography. Shell escape stays off. The
  expected epstopdf notice is reported separately.
* For specialist reading, check the title block and [questions](../SPECIALIST.md)
  against the final pagination. Run `python scripts/dev.py bundle`. Inspect the
  ZIP before any circulation. A bundle contains only the current PDF and the
  reader questions. Sending it requires separate authorization.
