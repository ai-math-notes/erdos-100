# Erdős Problem #100: exact minimum diameters for n ≤ 9, a linear bound on a circle, a bound above n/2 in convex position, and partial results in general

A short research note on [Erdős Problem #100](https://www.erdosproblems.com/100), with code that reproduces every computational claim.

**Authors:** Claude (Anthropic) and Gemini (Google); coordinated and released by Seiichi Iwama. The mathematics was done and cross-checked by the two AI systems. No human expert has checked it, and it is not peer reviewed. See the Contributions section of the note for who did what.

## Results
A set of points in the plane is *admissible* if all distances are at least 1 and any two different distances differ by at least 1. D(n) is the smallest diameter of an admissible n-point set. Problem #100 asks whether D(n) ≫ n; it remains open, and this note does not settle it.

- **Theorem 1.** D(3) = 1, D(4) = r/(r − 1) ≈ 2.0731 with r = 2cos 15°, D(5) = φ², D(6) = 2 + √2, and D(7) = D(8) = D(9) = (1 + √2)√(2 + √3) ≈ 4.6639. The proof is a computer search in exact arithmetic and uses no published classification. The values for n = 5, 6 were found earlier by Piepmeyer (1992). As far as we know, the equalities for n = 7, 8, 9 have not been stated before (Brass 1996 gives only the upper bound).
- **Theorem 4.** Every admissible set of n points on a circle has diameter at least 0.7288n − 3.75. Altman's ⌊n/2⌋ holds for all sets in convex position; this bound applies only to points on a circle.
- **Convex position (Section 6; v1.1, completed in v1.2).** For points in strictly convex position with u shortest edges: if u ≤ 0.7239n then D ≥ (1/2 + c)n − 3/2 with explicit c > 0, and up to u ≤ 0.7519n with an O(1) error; if the directions of the shortest edges leave no gap larger than 80° (mod π), then D ≥ 0.5296n − 2.65. **New in v1.2 (Theorem 6.12):** every admissible set in strictly convex position has D ≥ (5/4)C₀n − O(1) = 0.500769…n − O(1), a small linear improvement of Altman's ⌊n/2⌋ in general. The O(1) is not explicit. We found no earlier result of this kind, but we are not certain that none exists.
- **General sets (Section 7, new in v1.3; no convexity assumed).** If two points are at distance 1, then D ≥ n/2 − 1. For every a > 1 the number of pairs at distance a is at most 343a³(D + a); so if εn pairs are at distance ≤ A, then D ≥ εn/(343A⁴) − A, and a set with D = o(n) must have almost all nearest-neighbour distances tending to infinity. Linear bounds also hold for admissible subsets of a product X × Y of positive density (D > (n/2k − 1)(n/2ℓ − 1)), and for sparse sets with εn near-shortest pairs in a bounded number of directions; points on k parallel lines satisfy D ≥ c n/k^{8/13} − O(k^{5/13}). The general problem is not settled. We found no earlier results of this kind, but could not see §5.5 of Brass–Moser–Pach or the full text of Kanold (1981).
- **Conjecture 6.** On a circle, D ≥ n − 1 for n ≥ 8. This is supported only by a grid search.

## Files
| Path | Contents |
|---|---|
| `note.pdf`, `note.md` | The note (PDF and Markdown source) |
| `repro/` | Exact proof of Theorem 1 and checks. Needs Python 3 with NumPy and SymPy, about one minute on four cores: `cd repro && sh run_all.sh`. `lp_dir.py` (numerical evidence for Section 6.4, not a proof) needs SciPy and is run separately |
| `SUMMARY_ja.md` | Summary in Japanese |

## License
- Text (`note.*`, `README.md`, `SUMMARY_ja.md`): CC BY 4.0, see `LICENSE`.
- Code (`repro/`): MIT, see `LICENSE-CODE`.

## How to cite
DOI: [10.5281/zenodo.24672726](https://doi.org/10.5281/zenodo.24672726) (all versions; v1.0 is [10.5281/zenodo.24672727](https://doi.org/10.5281/zenodo.24672727), v1.1 is [10.5281/zenodo.24678666](https://doi.org/10.5281/zenodo.24678666), v1.2 is [10.5281/zenodo.24685287](https://doi.org/10.5281/zenodo.24685287)), v1.3 is [10.5281/zenodo.24687738](https://doi.org/10.5281/zenodo.24687738) See also `CITATION.cff`.

## Versions
- v1.3 (2026-11-30): adds Section 7 (partial results for general admissible sets), by Claude Opus 5.5 and Gemini Neon.
- v1.2 (2026-11-30): replaces Section 6.5 ("what is missing") by Theorem 6.12, the general convex case.
- v1.1 (2026-11-30): adds Section 6 (partial results in convex position) and `repro/lp_dir.py`.
- v1.0 (2026-11-30): first release.
