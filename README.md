# Uniform Finite Regularity for Ivrii's Conjecture on Bounded Euclidean Billiards

**Peiwei Wu and Qian Peng**  
December 16, 2026; expanded December 25, 2026

[Earlier manuscript on Zenodo](https://doi.org/10.5281/zenodo.25292999) · [PDF of the expanded manuscript](main.pdf)

## Result and hypotheses

Assuming the five formal-optics results stated in the paper, the regular periodic states of a bounded Euclidean billiard have measure zero on the collision section and for the interior flow. The boundary regularity is fixed before the period. Theorem 1.1 gives $k(2)=2$, $k(3)=8$ and the computable bound (1.1) for $d\ge4$. Corollary 11.2 includes every bounded convex planar domain at transverse contacts with unique support. On a Lipschitz planar boundary it suffices that in one period all but at most one contact lie on countably many prescribed pieces with $C^1$ representatives of both height and slope. Corollary 11.1 treats returns to the incoming oriented line for countably many mirror patches.

The result concerns finite, transverse itineraries. It gives neither a spectral remainder nor a period-independent bound on the order of contact at an individual return. The stated differentiability bounds are sufficient. The DOI above identifies the earlier deposit. The improved sufficient regularity bounds, the planar convex case and the exterior-ray corollary are developed in the expanded manuscript here.

The five inputs are from [Peng and Wu, *Finite-Order Nondegeneracy and Measure-Zero Periodic Trajectories for Smooth Euclidean Billiards*](https://doi.org/10.5281/zenodo.25514663). They consist of the incidence dichotomy and free product (Proposition 1.2 and §1.5), the common-ray lemma (Lemma 4.1 and §3), reversible transports of marked jets (Proposition 2.3 and §§9.3, 9.6, 12.1, 13.4), freeness at the ends of reduced open words (Theorem 18.1(1)), and zero action (Theorem B). Under these inputs the paper answers Question A.5 there.

## Reading the proof

Section 2 reduces the problem to measured data along one itinerary. Theorem 3.3 separates products on a measurable set of transverse projections. The planar construction in §4 and the several-variable construction in §§5–7 prove Proposition 2.2. Sections 8–10 transfer algebraicity through a real formal family, recover first data at focal contacts and rule out the return by its positive action. Section 11 gives geometric consequences. Theorem 11.3 uses only Theorem B to exclude positive measure for $C^2$ returns in every dimension when each pair of contact positions gives local coordinates. It suffices to test the pairs among the occurrences left after exempting smooth mirrors. Remark 11.5 explains a limitation of prolonging measured slopes on arbitrary surface patches.

## Files and reproduction

The source `main.tex` includes its bibliography. The PDF requires no external figures. With Tectonic and Python 3 installed, run

```sh
tectonic main.tex
python3 -I -B verify.py
```

Tectonic may download its standard resources on first use. The script uses the Python standard library and requires assertions to be enabled. It checks a two-direction focal example, cubic pullback ranks 16 and 12, and 3, 230 and 13,551 leader-pair tests for one, two and three graph variables at cutoff four. It also checks the two-variable stopping rule by enumerating possible layer sets, merging repeated sets at each stage. It finds 19 distinct stopping transitions at degrees four through six. Every remaining path fills degree seven. The infinite cone argument and the regularity gain in that last case are proved in §6.

## Verification scope

All results are proved on paper subject to the stated hypotheses. The finite examples in `verify.py` are illustrative. No calculation supplies a premise of the geometric theorem.

A separate Lean 4 development for the earlier manuscript is outside this folder. It checks the earlier cutoff construction and parts of the pencil, differential-algebra, Taylor and low-period arguments. The general implication retains four inputs, including a measured lift for at least three hits, realization by formal mirrors, a zero-action hypothesis and a suspension identity on periodic starts. It does not derive the geometric theorem from the five optical results. Its earlier planar tree bound does not certify the new planar or three-dimensional thresholds, the transverse product theorem, the rough-wall and exterior-ray results, or Theorem 11.3.

## License

[Creative Commons Attribution 4.0 International](LICENSE).
