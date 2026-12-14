#!/usr/bin/env python3
"""Minimum spanning tree total weight (or -1), fastest exact solver.

Kruskal over edges sorted by weight, union-find with path halving and
union by size, stopping as soon as n-1 edges are taken. Parsing is one
bulk read whose separators are translated to commas so the C JSON parser
converts every integer (measured faster than split + map(int, ...)).
Two edge layouts, chosen by density: sparse graphs pack each edge into
one int (weight << 32 | u << 16 | v; vertices < 2**16) so the sort
compares plain ints; denser graphs sort edge indices by weight through
list.__getitem__ as the key, which avoids building packed big ints when
the scan will touch many edges. Weights and the total are exact Python
ints (the answer can pass 2**63); loops never enter the tree.
"""
import json
import os
import sys

_TRANS = bytes.maketrans(b" \n", b",,")


def solve(data):
    nums = json.loads(b"[" + data.translate(_TRANS).rstrip(b",") + b"]")
    n = nums[0]
    if n == 1:
        return 0
    m = nums[1]
    if m < n - 1:
        return -1
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    if m > 3 * n:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        for i in sorted(range(m), key=ws.__getitem__):
            u = us[i]
            v = vs[i]
            if u == v:
                continue
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
        return -1
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
             if u != v]
    edges.sort()
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += e >> 32
        taken += 1
        if taken == need:
            return total
    return -1


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
        names.sort()
        in_path = os.path.join(in_dir, names[0])
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")
        os.makedirs(out_dir, exist_ok=True)
    with open(in_path, "rb") as f:
        data = f.read()
    ans = solve(data)
    with open(out_path, "w") as f:
        f.write(str(ans))
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
