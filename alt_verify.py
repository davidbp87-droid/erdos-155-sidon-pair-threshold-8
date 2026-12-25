#!/usr/bin/env python3
"""Independent verification via difference multisets (Counter), no sum check."""
from collections import Counter
import pathlib

def diff_counter(A):
    return Counter(abs(x - y) for i, x in enumerate(A) for y in A[i + 1:])

def check(B, C, ordered=False):
    cB, cC = diff_counter(B), diff_counter(C)
    assert sum(cB.values()) == 28 and sum(cC.values()) == 28
    assert max(cB.values()) == 1 and max(cC.values()) == 1, "not Sidon/Golomb"
    assert not (set(cB) & set(cC)), "difference sets overlap"
    assert len(set(cB) | set(cC)) == 56
    if ordered:
        assert all(b <= c for b, c in zip(sorted(B), sorted(C)))
    return max(max(B), max(C))

def main():
    w = {}
    for line in pathlib.Path(__file__).with_name("witness.txt").read_text().splitlines():
        name, rest = line.split(":")
        w[name.strip()] = [int(x) for x in rest.split()]
    assert check(w["pair B"], w["pair C"]) == 77
    assert check(w["ordered B"], w["ordered C"], ordered=True) == 86
    # Mutation control: shift ordered C down by 1 breaks b_i<=c_i at i=0 (1<=4 ok)
    # and creates difference collisions; either way it must not pass as ordered k=86.
    C2 = [c - 1 for c in w["ordered C"]]
    try:
        check(w["ordered B"], C2, ordered=True)
        print("note: shifted ordered witness also valid (would improve bound)")
    except AssertionError:
        print("mutation control rejected")
    print("Counter verifier: both witnesses valid, 56 distinct differences each")
    print("PASS")

if __name__ == "__main__":
    main()
