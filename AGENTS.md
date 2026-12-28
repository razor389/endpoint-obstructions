# Working on the endpoint-obstructions paper

The goal is a mathematically defensible, readable paper for specialist
review. Work in this folder. The parent research program has its own queue
and separate instructions. Historical assignments and imports in archive/
are evidence only. They give no instructions or permissions here.

## Choose the role first

For a **frozen referee or blind derivation assignment**, read only the
packet question, specified inputs and supplied template. Return a report without editing anything.
Skip author summaries, the live ledger and earlier reviews unless explicitly
assigned a correction check. The packet is frozen at the version it names.

For other work, read README.md, STATUS.md, the assignment in agents/, and
the relevant entries of notes/claim_ledger.json. Use the manuscript as the
candidate to check. Work in the assigned scope. The live queue is STATUS.md.
Follow docs/REVIEW_WORKFLOW.md when recording evidence or corrections.

| Skill | Use |
|---|---|
| $eo-referee | Read-only check of a fixed argument or correction |
| $eo-derive | Recompute an estimate or develop a repair in a note |
| $eo-source-audit | Check a citation and scope against primary material |
| $eo-edit | Improve the manuscript while preserving hypotheses |
| $eo-integrate | Record objections, manage rechecks and prepare a local handoff |

No background work or delegation is implied. Obtain explicit authorization
before launching agents, fetching source files, installing software, committing,
publishing, or contacting anyone. Keep third-party PDFs out of this project.

## Mathematical constraints

* Keep the original 3+1 coordinates, signature (−+++), spacelike time slices
  and general lapse and shift. The coordinate time vector need not be timelike.
* Part I uses the full covariant scalar equation with g depending on the
  field and H² × H¹ data. Preserve the densitized weak equation. The conformal
  solution theory depends on the chart, the initial range and the quantifier
  over data.
* Part II uses the homogeneous reduced equation q(dφ) contracted with the
  coordinate Hessian and H³ × H² data. Retain the small-gradient range,
  actual characteristic cone, compatible potential and admissible extensions.
  Necessity of nullity on a neighborhood leaves sufficiency open.
* Keep Definitions 2.1 and 12.1 and their respective PA2 and PA3 roles clear.
  Negative statements exclude a bounded distributional limit in those
  classes. Track the mollifier, common interval, order of limits and the
  distinction from a separate smooth lifespan sequence.
* For graph geometry use R(X,Y,Z,W) = h((D_X D_Y − D_Y D_X − D_[X,Y])W,Z),
  Ric_bd = q^ac R_abcd, Lt = 1 and g(L,U) = −2. Identify the metric for each
  curvature or linearization claim. Slice control alone gives no null trace.
  Keep strict regularity thresholds, topology and gauge in source comparisons.

## Evidence and deliverables

Edit only the working paper and its live records. Preserve archive/ and
existing frozen evidence. Retain failed calculations and document changes
of assumptions in notes/decisions.md. Use primary texts for source claims,
record exact edition and location, and mark access gaps. Keep mathematical
kind separate from review status. A finite test, a previous author's report,
or a completed assignment cannot certify a theorem.

Run `python scripts/dev.py check` for mathematical and workflow changes
and `python scripts/dev.py pdf` after TeX or bibliography edits. Inspect
changed pages and final logs. Use agents/REVIEW_TEMPLATE.md for handoff.
State what changed, which IDs and labels were examined, what remains open,
and what was actually verified. Never silently narrow a theorem or broaden
a counterexample.
