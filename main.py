"""Exact minimum spanning tree solver.

Reads one graph from /input/<id>.in (the only file in that directory, as
the grader mounts it) and writes the answer to /output/<id>.out.

Input: first line n (vertices) and m (edges); then m lines, each u, v, w:
an undirected edge between vertices u and v (numbered 0 to n - 1) of
weight w, with 0 <= w < 2^62. Output: one line, the total weight of a
minimum spanning tree of the whole graph, or -1 when the graph is not
connected. A graph of one vertex is connected and its answer is 0.

Method: Kruskal's algorithm. Edges are grouped from the parsed integers
without copying, sorted by weight with a key, then scanned once with a
union-find structure (path halving, union by size) until n - 1 edges are
taken or the edges run out. All weights and the total are exact integers,
so answers past 2^63 are written in full. Loops and repeated edges need
no special case: a loop joins a vertex to itself and is skipped by the
union-find test, and of repeated edges only the lightest one that joins
two different components is ever taken.
"""

import os
from operator import itemgetter

INPUT_DIR = os.environ.get("MST_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MST_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        it = iter(nums)
        next(it)
        next(it)
        edges = list(zip(*[it] * 3))
        edges.sort(key=itemgetter(2))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for u, v, w in edges:
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
