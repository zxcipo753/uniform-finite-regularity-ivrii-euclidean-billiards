# Uniform Finite Regularity for Ivrii's Conjecture on Bounded Euclidean Billiards

**Peiwei Wu and Qian Peng**  
December 16, 2026

Assuming the five formal-optics results of Peng and Wu listed after Theorem 1.1, the paper gives a dimension-only integer regularity bound for nullity of the regular periodic set on the collision section and in interior phase space. The bound is independent of the domain, the word and the period. The argument does not determine the optimal threshold or settle whether two derivatives suffice.

The companion preprint [PW] is the 104-page edition of December 15, 2026 ([doi:10.5281/zenodo.25235033](https://doi.org/10.5281/zenodo.25235033), companion source tag `v2.0.0`, [commit `040c79b`](https://github.com/zxcipo753/ivrii-conjecture-smooth-euclidean-billiards/tree/040c79bbccfa5cb41e6ee86d44c75912117ea722)). The uniform bound answers Question A.5 on p. 102 of that edition.

## Files

- `main.tex` — standalone LaTeX source, with an internal bibliography and explicit statements of the formal-optics inputs.
- `main.pdf` — compiled manuscript.
- `verify.py` — independent, exact checks of finite leader configurations, a mirror and focal-polynomial model, and cubic pullback ranks.

## Build and check

Run from this directory with Tectonic and Python 3 installed:

```sh
tectonic main.tex
OMP_NUM_THREADS=1 python3 -B verify.py
```

Tectonic may download TeX resources on first use. No separate bibliography processor or external manuscript files are required. The checks use only the Python standard library; run with assertions enabled (no `-O`). A successful run exits with status 0 and reports 3, 230 and 13,551 leader-pair checks for the three sample dimensions. The calculations illustrate the proof and are not premises of the theorem.
