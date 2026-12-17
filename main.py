import os
from _heapq import heappop, heappush, heapify
from itertools import islice

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if not name:
        name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))

    out = []
    # Walk the flat int list with one iterator: islice bounds each map's
    # roads without copying a slice of the list per map.
    it = iter(nums)
    for _ in range(next(it)):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = list(islice(it, s))
        if m == 0:
            out.append(f"{s} 0")
            continue
        if s == n:
            # Every node is a hub at distance 0; skip its roads unread.
            for _ in islice(it, 3 * m):
                pass
            out.append(f"{n} 0")
            continue
        # Adjacency lists of packed roads: (length << 13) | head node.
        # Node ids stay below 8192 (n <= 5000), so packing is exact.
        adj = [[] for _ in range(n)]
        roads = islice(it, 3 * m)
        for u, v, w in zip(roads, roads, roads):
            adj[u].append((w << 13) | v)

        # Multi-source Dijkstra from every hub at distance 0. Heap entries
        # are packed as (distance << 13) | node, one int per entry.
        dist = [INF] * n
        heap = hubs[:]
        for h in hubs:
            dist[h] = 0
        if s > 1:
            heapify(heap)
        push = heappush
        pop = heappop
        count = 0
        total = 0
        while heap:
            key = pop(heap)
            d = key >> 13
            u = key & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                v = e & 8191
                nd = d + (e >> 13)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
