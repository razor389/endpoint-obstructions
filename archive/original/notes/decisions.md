# Historical decisions for the obstruction paper

## D001 — 2026-09-29: scope
Fixed coordinates, 3+1, covariant scalar Box, metric g(phi). Derivative-dependent
minimal-surface results are context, not substitutions for the model.

## D002 — 2026-09-29: non-shock language
Use the reference-state classical null identities as an initial diagnostic
class, not an all-background non-shock claim. All-state cone degeneracy is
kept as a rigidity test, not an admissible shortcut to the desired theorem.

## D003 — 2026-09-29: geometry
Keep general lapse/shift in smooth identities; Lt=1 null normalization. The
unit-lapse/zero-shift model is an explicit original coefficient subclass.

## D005 — 2026-09-29: status and verification
No endpoint theorem or complete mass-aspect/parametrix contract is claimed.
Finite exact-arithmetic checks passed; independent general identity review
and all low-regularity estimates remain separate tasks.

## D006 — 2026-09-29: sources and delivery
Bibliography-only Lindblad entries are marked. No full-text third-party PDFs
or fonts are distributed. Optional source fetching is opt-in and not needed
for the local build. No additional agents have been launched.

## D007 — 2026-09-29: first-session Gate 0 decision
The complete covariant expansion at a nonzero background has a non-null
quadratic interaction (M03). Gate 0 is not cleared. This is an algebraic
failure of all-background null structure, not an R3 endpoint counterexample.
No claim of a surviving nonconformal endpoint class is made. The original
1996/1998 primary theorem texts remain unavailable despite publisher access
attempts; the exact solution-level localization gap is retained in task 01.

## D010 — 2026-09-29: retain covariant N=0 after scope clarification
The user explicitly confirmed the current covariant equation, N=0, after
being asked to distinguish it from the homogeneous reduced equation N=-H.
The exact planar null system retains a squared incoming derivative. No
all-background non-shock condition is added to the coefficient hypotheses.

## D011 — 2026-09-29: source upgrade and proposed obstruction
The user supplied lindblad_quasilinear_counterexamples.pdf at the project
root. It was left in place, hashed, rendered locally and read at pp. 605-612
and 618-622. Lindblad1998 is upgraded to targeted full-text verification;
Lindblad1996 remains bibliography-only. The source's positive-label
exponential concentration is distinguished from an interior shock.
The new note 01-background-transfer.md gives a proposed exact covariant
logarithmic-cap construction, compact Sobolev extensions, and an explicit
causal domain. It records the failed unregularized fixed-cone shortcut.
M05 is a smooth lifespan-or-norm-inflation dichotomy; M06 adds an explicit
local classical consistency hypothesis to rule out a continuous endpoint
flow. Independent review is still required. The generic target M02 is not
marked disproved, and no rough distributional nonexistence theorem is claimed.
No TeX theorem statement is changed before this review.

## D012 — 2026-09-29: distinguish reference-null global theory from this sequence
The user requested review and proposed a stronger counterexample without
characteristic collapse. The authoring-agent audit checks the existing
extension, causal localization, and volume factors, but rejects that stronger
interpretation: mu=J/c, J(t_n)=epsilon_n, and every full-space classical
solution for the constructed data has lifespan at most 1/k_n. The data have
initial gradients at least c n^2, so high-regularity small-data global
existence does not apply. A uniform lower bound for J prevents local endpoint
norm inflation within this ansatz. M07/M08 record these calculations; L02
records the source scope, and L03 the simultaneous smooth/Sobolev extension.
No equation, source, or failed calculation was changed to obtain this verdict.

## D013 — 2026-09-29: test the general covariant class before optical closure
The general simple-wave cancellation M09 retains lapse and shift. M10 proposes
a conditional obstruction whenever a characteristic speed varies at a fixed
admissible state, using a tangent enclosing causal cone and strongly
convergent H2 x H1 compact data. The velocity derivative is retained so affine
speeds are covered. If confirmed, an endpoint theory satisfying local
classical consistency at every admissible datum would require conformality
on the field interval. M02 is not marked disproved: independent review,
the intended solution-class interface, and any restricted-data variant
remain consequential. No uniform near-zero obstruction for every family is
claimed by this fixed-background argument. No second agent or reviewer ran;
no new result was promoted to a TeX theorem.

## D014 — 2026-09-29: prioritize the general obstruction, accept collapse
The user explicitly accepted characteristic collapse as the endpoint
breakdown mechanism and asked to continue the general obstruction. A
construction with global approximants and no characteristic degeneration is
not an active requirement. The equation remains covariant Box_g(phi) phi=0,
N=0, in the original coordinates and H2 x H1 topology.

## D015 — 2026-09-29: one rough datum and a stated proper-solution class
The unregularized speed profile has a folded characteristic map. The new
argument only inverts its outgoing branch beyond its positive return to the
supporting plane; it does not erase the earlier failure to place an interior
caustic in the fixed comparison cone. The exact local H2 norm diverges as
t -> 0+ while its initial H2 x H1 data are finite. M11 uses an explicit
smooth-approximation clause PA and the complete covariant difference identity
A03 to prove local agreement. It therefore does not assume continuity of a
solution map or arbitrary rough weak--strong uniqueness. A massive scalar
stress includes the zero-order energy with the correct boundary sign even
when the coordinate time vector is not timelike.

## D016 — 2026-09-29: uniform near-zero localization
M12 chooses the one-sided field interval with width at most m/(1+M^2), where
m bounds the varying speed derivative below and M bounds support-point
motion. This keeps the tangent comparison radius and Sobolev extension
constants uniform near zero. The amplitude may depend on m; its costs are
explicit in (P.30). If cones change in every neighborhood of zero, the
resulting proper-solution counterexample data can be arbitrarily small, even
for a reference-null or infinitely flat coefficient family. These remain
authoring-agent proof drafts pending independent review. The conclusion
without PA is left to a separately stated weak--strong uniqueness problem.
No agent was launched, no source PDF was added, and no TeX theorem was
promoted or committed.

## D017 — 2026-09-29: standalone obstruction manuscript and native build
The user requested a full writeup and separate PDF for the proposed
obstruction. `papers/covariant-obstruction.tex` now gives self-contained
statements and proofs of M11/M12, including M01/M09/A03, both volume factors,
the massive-stress smooth comparison, uniform localization, and the strong
classical-persistence consequence attached to M10. The normalization of
the incoming vector is stated explicitly with general lapse. Slashed
derivatives use the slashed package. The original notes, failed shortcut,
PA restriction, and pending independent review are preserved.

At the user's suggestion, the neighboring timelike-minimal-11-4 Makefile,
LaTeX configuration, Python helper, and log checker were inspected read-only.
The same optional-Make/native-Python approach is adopted here, retaining this
project's pdflatex/biber recipe. `scripts/dev.py` builds either or both PDFs
and checks the final logs. No neighboring files or global settings were
changed. LuYao2022 is promoted from a supplemental source record to a TeX
bibliography entry without broadening its verification. Claim tags remain
unchanged; there is no second-person review, new agent, or commit.

## D018 — 2026-09-29: detached Speck-notation edition
The user requested a separate PDF with Speck's notation while preserving
the first obstruction paper and its results. A detached prototype was
created with a translated body and a notation appendix; it was subsequently
discarded under D019. The original source, PDF, bibliography,
claim ledger, review/report, and workbook PDF have a recorded SHA256
baseline in `notes/01-speck-edition-baseline.json` and remain unchanged.

The scalar becomes Psi, the optical function u, the initial data ring-Psi
and ring-Psi_0, and the incoming null vector underlined L. Speck v1 uses
unit lapse; our equation retains general lapse and shift. The appendix
derives the required lapse factors, with inward R and rescaled R=mu R/nu,
and the identity v_z=-(B/2)G_LL. No conformal rescaling, coordinate change
of the unknown, or new solution assumption is introduced. Slashed
derivatives use the slashed package. The new XeLaTeX build has its own
job name and output. Existing PDF build recipes are unchanged.

No new PDE result, source PDF download, independent reviewer, sub-agent,
software installation, or commit is part of this notation task.

## D019 — 2026-09-29: discard the typography experiment; resume the proof
The user rejected the Speck-style edition and asked to work through
`build/covariant-obstruction.pdf`. Removed the alternate TeX sources, PDF,
previews, translator, edition-specific regressions, and build target.
Restored the two-document build and README/STATUS links. The first manuscript,
its PDF, bibliography, ledger, review/report, and workbook PDF still match
the seven original SHA256 values in the D018 baseline. They were not rebuilt.
The primary-source convention checks and this decision history are retained;
no mathematical result or proof-status tag was changed.

The next focused reading is Lemma 7.2 of the original manuscript: the
covariant difference equation, general-shift boundary sign, and bootstrap
constants on a fixed compact cap. This is a working author review, not a
new independent-review claim. See `notes/01-comparison-walkthrough.md`.

## D020 — 2026-09-29: review growth, localization, and smooth persistence
Resumed the original obstruction review in
`notes/01-growth-localization-review.md`. The exact Hessian and both volume
factors yield Proposition 6.2's exponent; an explicit positive limiting
band integral confirms the leading coefficient. The remainder ratio costs
V_2/m^2, which is harmless only after fixing the datum before t tends to
zero. Theorem 1.3 instead makes the spatial radius uniform by shrinking
the state interval and pays lambda/m and lambda^2/m^3 through its amplitude
choice. No uniform singular time across the data sequence is claimed.

The Proposition 9.1 check records that the slope modification is supported
near the tip while its primitive can have a nonzero constant offset outside
that region. Uniform primitive/coefficient convergence supplies the required
strong data convergence. The explicit evaluation curve stays inside the
comparison domain and reaches a finite limiting point; it need not be a
null generator when transverse drift varies with the state.

No fatal defect was found in these steps, but this remains an author review.
The original source, PDF, bibliography, claim ledger, and earlier manuscript
review/report are preserved. All 28 existing regression groups passed via
the native Python helper; no TeX change, PDF rebuild, source fetch, agent
launch, or commit was made. PA remains a stated solution-class restriction;
the rough E03 weak–strong estimate is not supplied by this review.

## D021 — 2026-09-30: develop the derivative-dependent extension separately

The user authorized q(d phi):Hess(phi)=0 at H3 x H2 in the original
coordinates, retaining PA and preserving the earlier covariant obstruction.
Created a separate proof draft, PDF target, regression file and task/review
record. The two equations are kept distinct: the extension uses the reduced
homogeneous operator and is not silently replaced by Box_{h(d phi)} phi.

The compatible gradient curve p'=(-v,e) gives 2 B V'=N. Integrating the
potential explicitly supplies its H3 third derivative and the H2 velocity
datum. The causal-cap comparison requires gradient closeness, commutation
of the reduced equation before conversion to stress energy, and the
w_tt bound in H^{m-1}. A uniform extension estimate pays lambda/m and
lambda^2/m^3, even for an infinitely flat null defect near zero.

The fixed-state theorem is stated only for small gradient states. A
general distant affine background need not admit a compact localization
inside an arbitrary admissible gradient domain; that assumption is not
hidden in the theorem. The minimal-surface identity supplies an exception
without implying sufficiency for all nonlinear-null coefficient families.

DD01-DD06 are new claims; earlier claims and source/PDF contents are not
revised. Independent review and any eventual combined paper are deferred.
The bibliography is unchanged; targeted new source inspections are appended
to the reading map and manifest. No agent was launched, software installed,
source PDF downloaded, or commit made. Verification is recorded in the
separate task review rather than inferred from symbolic checks.

## D022 — 2026-09-30: review derivative comparison and uniform localization

The user requested the next review of the separate derivative-dependent
extension. The focused author review found no fatal defect in DD02/DD03
and expanded the proposed proof. Solving for w_tt before commutation
controls H^{m-1} and the second-derivative coefficient bounds without
circularity. Conversion to the covariant stress identity occurs only
after commuting the reduced equation. The outgoing massive flux is now
an explicit sum of nonnegative terms with arbitrary lapse and shift.

The extension calculation displays the weighted top derivatives, both
terms in the cutoff affine gradient, and the order of choices: the ODE
neighborhood, radius, extension, and small-state threshold precede the
possibly vanishing speed derivative; the profile amplitude pays its
inverse powers. Lu–Yao v1's fixed-domain extension statement was rechecked.

Corrected "locally bounded H3" in the derivative abstract/proof to the
already stated L-infinity((0,T);H3) conclusion. Boundedness only away from
the initial time is not contradicted. The theorem statements, PA3 class,
and claim statuses are unchanged. No source/PDF/proof change was made
to the original covariant obstruction.

All 37 regression groups passed, including two new finite checks of the
general-shift massive current and time-gradient conversion coefficients.
The separate derivative PDF rebuilt to 12 pages with clean final logs
and slashed loaded; pages 5, 6, 8, and 9 were visually inspected.
The follow-up record is notes/08-comparison-localization-review.md.
Independent review, unrestricted weak uniqueness, and a sufficiency
theorem for nonlinear-null families remain separate. No agent, source
PDF download, software installation, or commit was involved.

## D023 — 2026-09-30: focused concentration and smooth-lifespan check

The user explicitly requested the remaining focused checks in Sections 5
and 7 of the derivative manuscript. Both arguments survive the author
review without additional hypotheses. The expanded proof gives the exact
positive limiting band coefficient, bounds the curvature-of-speed
remainder only after fixing the datum, and takes the PA approximation
limit before using times approaching zero.

The smooth regularization proof now displays the weighted b_epsilon'
tail bounds, uniform primitive convergence despite its nonzero offset,
inverse-coefficient convergence, and strong H3 x H2 convergence through
the common extension. It explicitly takes T_epsilon<T0 and proves
monotonicity of the full positive-label map before collapse.

The evaluating curve stays strictly inside the comparison ball for
t<T_epsilon and reaches its lateral boundary at collapse. This location
does not weaken the full-space obstruction: a smooth extension past the
finite limiting point would bound the diverging second derivative.
The curve need not itself be a null generator. These regularizations
remain distinct from the spatial mollifications in PA3.

The derivative PDF is now 13 pages. All 39 regression groups passed,
including an exact interior-margin check and 12 integrated band
diagnostics at 70 decimal digits. Final build logs are clean with
slashed loaded; pages 7, 10, 11, and 12 were visually inspected.
The record is notes/08-growth-persistence-review.md. The theorem
statements and claim statuses are unchanged; no unfilled estimate was
located in the two checked arguments. Independent review remains pending.
The original covariant work is preserved, and no agent, source PDF
download, software installation, global-setting change, or commit occurred.

## D024 — combine the accepted obstructions without altering the originals

2026-09-30. The user requested a polished combined paper preserving both
proofs, with more intuition, careful Lindblad attribution, and a discussion
of surviving nonlinear-null families. The new manuscript is
papers/endpoint-obstructions.tex, with a separate 33-page PDF.
Both standalone sources/PDFs and the original bibliography have unchanged
hashes. A check verifies all 180 transferred mathematical units modulo
labels and whitespace. PA2/PA3 remain explicit.

The improvement over Lindblad is stated as general coefficient criteria
and uniform background localization, including defects arbitrarily flat
at zero. The endpoint thresholds and concentration mechanism are already
present in his model results. No broader priority claim is made.
CP01/CP02/CP04 add direct null-family algebra; CP03 records the sourced
positive context with its topology and threshold qualifications.
The work is author-reviewed; independent review remains pending.

## D027 — integrate the conformal converse and structured null catalogue

2026-10-01. After the three-import discussion, the user authorized the
recommended integration into the combined obstruction paper. Task 12
adds a full conformal endpoint converse and universal-solvability
characterization, a densitized scalar weak convention, the null-family
catalogue with its overlaps, exact graph curvature, and an expanded
minimal-graph discussion with a conditional 11/4 curvature-flux count.
The elementary transform and algebra carry no priority claim.

Both original obstruction sources/PDFs and all 180 transferred mathematical
units are unchanged. The explanation of the scalar primitive offset is
placed after the preserved proof; the derivative proof is untouched.
PA2/PA3 stay on every negative conclusion. The stronger uniqueness
statement applies only inside a conformal range.

Task 11's combined-artifact hashes were verified before editing and are
retained unchanged as a historical baseline. Their runtime freeze is
explicitly retired for this user-authorized combined-paper revision,
not replaced by new hashes pretending no changes occurred. The original
artifact and exact mathematical-transfer checks remain active. Task 12
also protects the current workbook source/PDF and the three imported
packets; notes/12-integration-baseline.json records this transition.

The graph metric and the conformally related full-linearization metric
are distinguished. The Gauss formula is for the former. H11/4 x H7/4
controls graph curvature on spatial slices, but characteristic Hessian
traces and Sobolev geometry are additional hypotheses in NF11. The
mixed product for R dot L is identified as a more targeted candidate.
Neither full KRS curvature flux nor any new H3 or 11/4 endpoint PDE
theorem follows from these structural identities.

The three-paper division is retained: the combined obstruction/converse
paper; a general derivative-dependent H3 program using geometric
parametrices and multilinear estimates; and the separate fixed-graph
minimal-surface 11/4 project in the neighboring repository. This task
does not edit that repository or advance an unproved workbook estimate.
The workbook bridge and remaining analytic inputs are recorded in the
task-12 review. Author derivations and finite checks are not independent
mathematical review.

