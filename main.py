#!/usr/bin/env python3
"""Shortest Path Blitz — least total weight of a directed path per query.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
One Dijkstra (binary heap, exact integers) per distinct query source,
stopping once every target asked from that source is settled.
Standard library only, deterministic, no network.
"""

import heapq
import os

INF = 10 ** 30


def dijkstra(adj, src, targets):
    dist = {src: 0}
    heappush = heapq.heappush
    heappop = heapq.heappop
    heap = [(0, src)]
    settled = {}
    remaining = set(targets)
    while heap and remaining:
        d, u = heappop(heap)
        if d != dist.get(u):
            continue
        if u in remaining:
            settled[u] = d
            remaining.discard(u)
            if not remaining:
                break
        for v, w in adj.get(u, ()):  # neighbours of u
            nd = d + w
            if nd < dist.get(v, INF):
                dist[v] = nd
                heappush(heap, (nd, v))
    return settled


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return []
    n, m, q = nums[0], nums[1], nums[2]
    idx = 3
    adj = {}
    for _ in range(m):
        u, v, w = nums[idx], nums[idx + 1], nums[idx + 2]
        idx += 3
        if u in adj:
            adj[u].append((v, w))
        else:
            adj[u] = [(v, w)]
    queries = []
    by_source = {}
    for i in range(q):
        s, t = nums[idx], nums[idx + 1]
        idx += 2
        queries.append((s, t))
        by_source.setdefault(s, []).append((i, t))
    answers = [-1] * q
    for src, qs in by_source.items():
        targets = {t for _, t in qs}
        settled = dijkstra(adj, src, targets)
        for i, t in qs:
            if t in settled:
                answers[i] = settled[t]
    return answers


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "r", encoding="utf-8") as f:
        data = f.read()
    answers = solve(data)
    out_id = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_id + ".out"), "w", encoding="utf-8") as f:
        f.write("\n".join(str(a) for a in answers) + "\n")


if __name__ == "__main__":
    main()
