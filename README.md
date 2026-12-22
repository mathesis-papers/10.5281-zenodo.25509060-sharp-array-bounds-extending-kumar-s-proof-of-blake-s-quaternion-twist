# Sharp array bounds extending Kumar's proof of Blake's quaternion twist conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend Kumar's shift-one proof (Theorem 1, released 29 November 2026) of Blake's nonexistence conjecture for noncentral twists (arXiv:2611.19627v1, Conjecture 5.2, p. 8) to sharp bounds at each nonidentity shift of a quaternion array. The minimum squared norm of the twisted correlation is one for odd volume. For even volume it is two if both the shift in the twisted direction and the transverse size are odd, and zero otherwise. We attain each minimum by prescribing the summands along cycles of the translation.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25509061](https://doi.org/10.5281/zenodo.25509061)
- Concept DOI: [https://doi.org/10.5281/zenodo.25509060](https://doi.org/10.5281/zenodo.25509060)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [blake-noncentral-quaternion-twist](https://mathesis-omega-research.apps.chrono-ai.fun/papers/blake-noncentral-quaternion-twist?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp array bounds extending Kumar's proof of Blake's quaternion twist conjecture. Mathesis, version 1. https://doi.org/10.5281/zenodo.25509061

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9bbd6426a0210e263df72e68e164ac34077ccd3e/D5/S3/Combinatorics/QuaternionSequences/BlakeConjecture52.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9bbd6426a0210e263df72e68e164ac34077ccd3e/D5/S3/Combinatorics/QuaternionSequences/BlakeConjecture52.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9bbd6426a0210e263df72e68e164ac34077ccd3e/D5/S3/Combinatorics/QuaternionSequences/BlakeConjecture52.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9bbd6426a0210e263df72e68e164ac34077ccd3e/D5/S3/Combinatorics/QuaternionSequences/BlakeConjecture52.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
