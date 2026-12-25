# Adversarial review — #155

Self-audit by the producing agent (no independent human referee; David
did not personally check the mathematics).

- Second implementation: `alt_verify.py` uses difference-multiset
  counting, independent of `verify.py`'s pairwise-sum Sidon check.
  Both accept both witnesses (56 distinct positive differences each).
- Negative controls: mutated pair witness (C max 77→76) rejected;
  {1,2,3} rejected as non-Sidon; shifting ordered C down by 1 more
  (k=85) rejected (order fails at b_8=86 > 85).
- Small case: brute-force L2_pair(3)=8 reproduces the published table.
- Claim audit: only upper bounds L2_pair(8) ≤ 77, L2_ord(8) ≤ 86 are
  claimed. Exact values, lower bounds beyond counting (≥57), and any
  F(N+k)−F(N) ceiling implication are explicitly not claimed.
  Fixed-K annealing failures at K=72,74,76 are non-results.
- Novelty audit: #155 has an EPAD submission and Dec-2026 Zenodo
  deposits (declared in README); only the Δ=8 extension was not found
  in dated searches of 2026-12-25.
- Clean-copy test: see `clean_copy.log`.
