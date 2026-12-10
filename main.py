"""Shortest Path Blitz solver: exact single-source shortest paths per source group.

Reads each case from /input/<id>.in (N M Q, then M directed weighted edges,
then Q queries) and writes /output/<id>.out with one answer per query: the
least total weight from s to t as an exact integer, or -1 when unreachable.
With two path arguments it reads/writes those files instead; with neither it
falls back to stdin/stdout. Standard library only, deterministic.

Method: queries are grouped by source and each distinct source runs one
Dijkstra search that stops as soon as every target asked from it has been
settled; graphs whose heaviest edge is at most 64 use bucketed Dial search
instead of the binary heap. Distances are Python integers throughout
(answers can pass 2^53),
zero-weight edges and cycles are handled by the heap order, self-loops are
dropped during the build, and s == t answers 0 without a search.
"""

import os
import sys
from heapq import heappop, heappush


def solve_case(N, edges, queries):
    adj = [[] for _ in range(N)]
    adj_at = adj.__getitem__
    wmax = 0
    for i in range(0, len(edges), 3):
        u = edges[i]
        v = edges[i + 1]
        if u != v:
            w = edges[i + 2]
            if w > wmax:
                wmax = w
            adj_at(u).append((v, w))
    nq = len(queries) // 2
    ans = [-1] * nq
    by_src = {}
    for qi in range(nq):
        s = queries[2 * qi]
        t = queries[2 * qi + 1]
        if s == t:
            ans[qi] = 0
        elif s in by_src:
            by_src[s].append((qi, t))
        else:
            by_src[s] = [(qi, t)]
    for s, qs in by_src.items():
        dist = [-1] * N
        remaining = {t for _, t in qs}
        dist[s] = 0
        if wmax <= 64:
            # Dial's algorithm: bucket frontiers by distance instead of a binary heap.
            # Wins when edge weights are tiny (many ties, few distinct distances);
            # a stale bucket entry is skipped by the dist check on pop.
            buckets = {0: [s]}
            keys = [0]
            while keys and remaining:
                d = heappop(keys)
                lst = buckets.pop(d, None)
                if not lst:
                    continue
                for u in lst:
                    if dist[u] != d:
                        continue
                    if u in remaining:
                        remaining.remove(u)
                    for v, w in adj[u]:
                        nd = d + w
                        dv = dist[v]
                        if dv < 0 or nd < dv:
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                heappush(keys, nd)
                            else:
                                b.append(v)
        else:
            heap = [(0, s)]
            while heap and remaining:
                d, u = heappop(heap)
                if d != dist[u]:
                    continue
                if u in remaining:
                    remaining.remove(u)
                for v, w in adj[u]:
                    nd = d + w
                    dv = dist[v]
                    if dv < 0 or nd < dv:
                        dist[v] = nd
                        heappush(heap, (nd, v))
        for qi, t in qs:
            ans[qi] = dist[t]
    return ans


def solve_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    _n, M, _q = nums[0], nums[1], nums[2]
    edges = nums[3:3 + 3 * M]
    queries = nums[3 + 3 * M:]
    ans = solve_case(_n, edges, queries)
    return ("\n".join(map(str, ans)) + "\n").encode()


def run_files(in_dir, out_dir):
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if not names:
        return False
    os.makedirs(out_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(solve_bytes(data))
    return True


def main(argv):
    if len(argv) >= 3:
        with open(argv[1], "rb") as f:
            data = f.read()
        with open(argv[2], "wb") as f:
            f.write(solve_bytes(data))
        return 0
    in_dir = None
    out_dir = "/output"
    for env_in, env_out in (("MAKEFUN_INPUT_DIR", "MAKEFUN_OUTPUT_DIR"), ("INPUT_DIR", "OUTPUT_DIR")):
        ei = os.environ.get(env_in)
        if ei and os.path.isdir(ei):
            in_dir = ei
            out_dir = os.environ.get(env_out) or out_dir
            break
    if in_dir is None and os.path.isdir("/input"):
        in_dir = "/input"
    if in_dir is None and os.path.isdir("input"):
        in_dir, out_dir = "input", "output"
    if in_dir is not None and run_files(in_dir, out_dir):
        return 0
    sys.stdout.buffer.write(solve_bytes(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))