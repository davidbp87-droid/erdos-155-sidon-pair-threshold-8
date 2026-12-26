# Erdős Problem #155 — difference-disjoint Sidon pairs of size 8

> **Correction / citation update (2026-12-26).** This is **not sharp** (submission 3jth0g): d9gga2 already gives exact values for size 8, namely 71 unordered / 73 ordered; size 9 is the next case. Any wording below calling the size-8 threshold sharp/new is withdrawn. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Finite partial result only.** This does not settle Erdős #155 for any
k ≥ 3, does not solve the problem, and is not prize-eligible (no prize).

## Problem

Let F(N) be the size of the largest Sidon subset of {1,…,N}. Is it true
that for every fixed k ≥ 1, F(N+k) ≤ F(N)+1 for all sufficiently large N?
(erdosproblems.com/155; open for k ≥ 3, settled for k=1,2.)

Following the Erdős Problem a Day submission rw4u8q (PARTIAL, reviewed
2026-12-22/25), define L2_pair(Δ) as the least k admitting two Sidon sets
B, C ⊆ {1,…,k} of size Δ with disjoint positive-difference sets, and
L2_ord(Δ) with the extra condition b_i ≤ c_i for all i. That submission
certified exactly

    L2_pair(1..7) = (1, 3, 8, 14, 23, 35, 52),
    L2_ord (1..7) = (1, 3, 8, 14, 24, 37, 53).

## Result

Explicit witnesses for Δ=8 (see `witness.txt`):

    pair:    B = {1,13,20,22,53,54,59,76},  C = {1,4,12,28,48,63,73,77}
    ordered: B = {1,3,7,25,35,48,77,86},    C = {5,19,22,30,49,65,85,86}

Both pairs are Sidon with 56 pairwise distinct positive differences
across the two sets; the ordered pair also satisfies b_i ≤ c_i. Hence

    L2_pair(8) ≤ 77,   L2_ord(8) ≤ 86.

Counting gives L2_pair(8) ≥ 57 (56 distinct differences in {1,…,k−1});
exact values are not claimed. No implication for F(N+k)−F(N) ceilings is
claimed: those need lower bounds on L2_ord, not upper bounds.

## Novelty check and honest scope (2026-12-25)

- OEIS A003022 checked 2026-12-25 (page, Links, b-file): optimal Golomb
  ruler lengths through 28 marks (585); A143824 exact F(N) through
  N=586. Neither contains L2 thresholds.
- **#155 does not meet the "untouched" criteria, even literally:** it has
  an Erdős Problem a Day PARTIAL submission (rw4u8q, exact thresholds
  through Δ=7) and December 2026 Zenodo deposits (records 24704619 and
  24718802, 1 Dec 2026, failure-isolation results for k=3,4). Searches
  on 2026-12-25 (EPAD, Zenodo/DataCite-style, aiXiv) found no Δ=8
  threshold value or witness; absence in search is not proof of absence.
- A screening of #1–200 on 2026-12-25 found no viable problem untouched
  by everyone; this package is the finite extension of the Δ≤7 table
  above, declared as such.

## Method

Simulated annealing (`search_pair.c`, `search_ordered.c`, run with
`nice -n 10`) over two 8-element sets, penalising repeated/overlapping
positive differences (and order violations for the ordered case) plus
the maximum element. Pair witness found at seed 2026 (restart 324,
k=77); fixed-K runs at K=76, 74, 72 (seed 555, 35 s each) found no
witness — a non-result, not a lower bound. Ordered witness found at
seed 31415 (restart 239, k=87, then C shifted down by 1 to k=86).
See `search.log`.

## Verification

    ./run.sh

runs two independent verifiers: `verify.py` (Sidon via pairwise sums,
difference disjointness, negative controls, brute-force reproduction of
L2_pair(3)=8) and `alt_verify.py` (difference-multiset Counter method,
mutation control). See `ADVERSARIAL.md`.
