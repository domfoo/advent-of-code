# day06.py

from collections import deque


def find_center(graph: dict[int, set[int]]) -> int:
    eccentricities = {}

    for start in graph:
        dist = {node: -1 for node in graph}
        dist[start] = 0
        q = deque([start])

        while q:
            node = q.popleft()

            for neighbor in graph[node]:
                if dist[neighbor] == -1:
                    dist[neighbor] = dist[node] + 1
                    q.append(neighbor)

        eccentricities[start] = (max(dist.values()))
    
    min_eccentricity = min(eccentricities.values())

    return next(node for node, ecc in eccentricities.items() if ecc == min_eccentricity)


def parse(data: str) -> dict[int, set[int]]:
    graph = {}
    for line in data.splitlines():
        head, tail = line.split("-")
        head = int(head)
        tail = {int(s) for s in tail.split(",")}
        if head in graph:
            graph[head] |= tail
        else:
            graph[head] = tail
        for n in tail:
            if n in graph:
                graph[n].add(head)
            else:
                graph[n] = {head}
    return graph


def part1(data: str) -> int:
#     data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """
    graph = parse(data)
    return find_center(graph)


def part2(data: str) -> int:
    def bfs(start):
        dist, q = {start: 0}, [start]
        for a in q:
            for b in grid[a]:
                if b not in dist:
                    dist[b] = dist[a] + 1
                    q.append(b)
        return dist
    grid = parse(data)
    cs = [a for a in grid if len(grid[a]) == 2]
    d_A = bfs(cs[0])
    c_B = min(cs[1:], key=d_A.get)
    d_B, side = bfs(c_B), d_A[c_B]
    ref = {1:(47,30), 2:(29,59), 3:(56,35)}
    pos = {a: ((d_A[a]-d_B[a]+side)//2,
            (d_A[a]+d_B[a]-side)//2) for a in (*ref.keys(), 2026)}

    for i, j in ((0,1), (1,0)):
        for ox, oy in ((1,1), (1,-1), (-1,1), (-1,-1)):
            opts = {(x + ox*(pos[2026][i]-pos[a][i]),
                    y + oy*(pos[2026][j]-pos[a][j]))
                    for a, (x, y) in ref.items()}
            if len(opts) == 1: return ",".join(map(str, opts.pop()))
