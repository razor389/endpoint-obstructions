# Review record: combined paper / 2026-09-30 / author review

## Claim and status

The combined manuscript preserves M11/M12 and DD01-DD06 and their explicit
proper-approximation hypotheses. Existing proof statuses are unchanged.
This is an author integration and preservation review, not an independent
mathematical review or removal of PA.

CP01 and CP04 are smooth null-family identities. CP02 is a classification
only inside the stated Lorentz-invariant rank-one ansatz. CP03 is a
targeted established-source claim with the topology and strict regularity
thresholds recorded below.

## Assumptions and conventions

Both equations remain in fixed 3+1 coordinates, signature (-+++), with
spacelike original time slices and unrestricted admissible lapse/shift.
Part I is exactly Box_{g(phi)} phi=0. Part II is the homogeneous reduced
equation q(d phi):Hess(phi)=0. They have not been identified with each other.
The approximation properties are named PA2 and PA3 in the combined paper;
their content, state restrictions, and order of limiting arguments are
unchanged. The fixed-gradient theorem remains local near zero.

## Derivation or obstruction

The imported modules contain all original main statements and proofs:
covariant cancellation and cone rigidity; tangent causal balls; logarithmic
data and extension; exact Hessian/third-derivative formulas; both physical
volume factors; smooth comparison; uniform near-zero amplitudes; and
classical lifespan consequences.

The added exposition explains why a constant nonzero background tests a
reference-null family, why the gradient curve must be compatible, why the
potential costs one derivative, and why the time/approximation limits
cannot be exchanged. Internal proof-status appendices are kept in the
original papers and review records rather than reproduced as paper sections.

The affine example has q00=-1+2p1 and q01=q10=-p0, all spatial diagonal
entries one. Its cubic is identically zero. For
h=G+a tensor p+p tensor a+kappa p tensor p, inverse differentiation
gives N=-2q(a+kappa p,xi)q(xi,xi). In the rank-one ansatz, after dividing
by the positive scalar A, the null condition reduces to f'=f^2 and
f=-kappa/(1+kappa s). The rescaling to the standard minimal-graph equation
is asserted only for G=Minkowski, a=0, and kappa>0.

No general classification, new threshold, global regularity, or endpoint
sufficiency is claimed for these families.

## Derivative and frequency ledger

The obstruction derivative counts and physical measures are preserved.
There is no new frequency estimate in this editorial integration.
All later KRS discussion is prospective: no full curvature flux,
endpoint Strichartz estimate, or summation improvement is imported.
In particular, a geometric source theorem modulo reparametrization is
not turned into a fixed-graph Sobolev theorem without composition estimates.

## Sources

- Lindblad, published MRL 5 (1998), 605-622, user's local scan:
  Definition 1.1 and Theorem 1.2/(1.7), p. 606, visually re-read this turn.
  The k=2,ell=0 and k=3,ell=1 cases already contain the two model thresholds.
  Earlier inspections of Lemma 1.7, Theorem 1.8, and pp. 618-621 are retained.
  Our extension is the coefficient/background criterion, not the original
  concentration mechanism or a stronger positive-time singularity.
- Tataru, arXiv:math/0304397v1, 24 April 2003, Definition 11 and
  Conjecture 12, printed p. 218: nonlinear null definition only.
- Ai--Ifrim--Tataru, arXiv:2110.15296v2, 4 November 2021, Definition 1.2,
  Theorem 1.3/(1.20), Theorem 1.4, and (1.12): fixed graph, spatial
  dimension three, s>11/4, including smooth-limit uniqueness.
- Moschidis--Rodnianski, arXiv:2504.01244v1, 1 April 2025,
  Theorem 1.1, p. 5; Theorems 3.2/3.3 and the next remark, pp. 17-18:
  geometric near-flat data, s>8/3, uniqueness modulo reparametrization
  under the stated bounds; the authors discuss the R3 extension.
- KRS, arXiv:1204.1767v3, Section 2, Steps B-C, printed pp. 13-15:
  methodological separation of optical, parametrix, and multilinear inputs.

The original Lu--Yao and Speck citations and their scope remain unchanged.
Exact URLs and versions are in references/READING_MAP.md and manifest.json.
No third-party PDF was downloaded or added.

## Verification

Executed the native Make equivalents:

    python scripts/dev.py check
    python scripts/dev.py pdf --document combined

All 49 finite regression groups pass after the new framework was integrated,
along with reference/manifest/claim-path and preservation audits.
The 33-page combined PDF has no undefined references/citations or overfull
boxes, and its log confirms slashed is loaded. The initial sandbox build
failed because TeX Live could not resolve its AppData path; the approved
external build succeeded. No software was installed.

The preservation audit checks five protected files byte-for-byte:
both standalone sources, both PDFs, and the original bibliography.
It also compares 99 covariant and 81 derivative mathematical units in
the combined modules, modulo labels and whitespace. Its persistent input
is notes/combined_provenance.json. This is source preservation, not proof
validation. Six new null-family groups check the added algebra.

The first assembled PDF was visually inspected at PDF pages 1, 3, 29,
and 31; the subsequent affine-family revision at page 30 was inspected
as well. Rendered previews and build receipts are in build/.

## Remaining gap and next proposition

No missing estimate was introduced into the accepted obstruction statements.
Their independent mathematical review and the separate question of removing
PA remain as before. The active next task is the derivative-dependent
framework, not PA removal. Its conditional reconstruction proposition and
the optical/multilinear/stability gaps are recorded in the main workbook
and notes/10-derivative-framework-review.md.

## Changes

New manuscript root and six modules in papers/combined/; supplemental
bibliography; null-family and mathematical-preservation checks; task 09;
source records, ledger entries CP01-CP04, and decision D024.
Build/audit helpers now support the combined document. Default PDF builds
select the current workbook and combined paper, preserving the standalone
PDFs. Original covariant notes and the two standalone manuscripts were
not edited. No additional agent, commit, or neighboring-project edit occurred.
