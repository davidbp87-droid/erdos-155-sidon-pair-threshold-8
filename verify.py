#!/usr/bin/env python3
"""Definition-level verification for Erdős #155 difference-disjoint Sidon pairs."""
from itertools import combinations
import pathlib

def pos_diffs(A):
    return [A[j] - A[i] for i in range(len(A)) for j in range(i + 1, len(A))]

def is_sidon(A):
    # pairwise sums a+b with a<=b all distinct
    sums = [A[i] + A[j] for i in range(len(A)) for j in range(i, len(A))]
    return len(set(sums)) == len(sums) and len(set(A)) == len(A)

def check_pair(B, C, ordered=False):
    assert len(B) == len(C) == 8
    assert is_sidon(B) and is_sidon(C), (B, C)
    dB, dC = pos_diffs(B), pos_diffs(C)
    assert len(set(dB)) == 28 and len(set(dC)) == 28
    assert not (set(dB) & set(dC)), set(dB) & set(dC)
    if ordered:
        assert all(b <= c for b, c in zip(sorted(B), sorted(C)))
    return max(max(B), max(C))

def parse():
    out = {}
    for line in pathlib.Path(__file__).with_name("witness.txt").read_text().splitlines():
        name, rest = line.split(":")
        out[name.strip()] = [int(x) for x in rest.split()]
    return out

def main():
    w = parse()
    k_pair = check_pair(w["pair B"], w["pair C"])
    k_ord = check_pair(w["ordered B"], w["ordered C"], ordered=True)
    assert k_pair == 77 and k_ord == 86
    print(f"pair witness in [1,77]: B={w['pair B']} C={w['pair C']}")
    print("56 positive differences, all distinct across both sets; both Sidon (sum check)")
    print(f"ordered witness in [1,86] with b_i<=c_i: B={w['ordered B']} C={w['ordered C']}")
    print("hence L2_pair(8) <= 77 and L2_ord(8) <= 86")
    # Negative controls
    B, C = w["pair B"], w["pair C"]
    bad = C.copy(); bad[-1] = 76  # now C has difference 76-73=3 and B has 76-73? B: 59->? check collision exists
    try:
        check_pair(B, bad)
        raise AssertionError("mutated witness was accepted")
    except AssertionError as e:
        if "accepted" in str(e):
            raise
    assert not is_sidon([1, 2, 3])  # 1+3=2+2
    print("negative controls rejected as expected")
    # Small-case control: L2_pair(3)=8 by brute force (published table 1,3,8,...)
    def exists_pair(delta, k):
        sets = [A for A in combinations(range(1, k + 1), delta) if is_sidon(list(A))]
        diffs = [set(pos_diffs(list(A))) for A in sets]
        return any(not (diffs[i] & diffs[j]) for i in range(len(sets)) for j in range(len(sets)))
    assert not exists_pair(3, 7) and exists_pair(3, 8)
    print("small-case control L2_pair(3)=8 reproduced by brute force")
    print("PASS")

if __name__ == "__main__":
    main()
