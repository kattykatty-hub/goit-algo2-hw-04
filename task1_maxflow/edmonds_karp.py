"""edmonds_karp.py
Simple implementation of Edmonds-Karp (BFS-based Ford-Fulkerson).
Graph format: adjacency dict graph[u][v] = capacity
Returns (max_flow_value, flow_dict)
"""
from collections import deque, defaultdict

def bfs_level(residual, source, sink, parent):
    visited = set()
    q = deque([source])
    visited.add(source)
    while q:
        u = q.popleft()
        for v, cap in residual[u].items():
            if v not in visited and cap > 0:
                visited.add(v)
                parent[v] = u
                if v == sink:
                    return True
                q.append(v)
    return False

def edmonds_karp(graph, source, sink):
    residual = defaultdict(dict)

    for u in graph:
        for v in graph[u]:
            residual[u][v] = graph[u][v]
            residual[v].setdefault(u, 0)

    parent = {}
    max_flow = 0
    flow = defaultdict(lambda: defaultdict(int))

    while True:
        parent = {source: None}
        if not bfs_level(residual, source, sink, parent):
            break

        # Find bottleneck
        v = sink
        bottleneck = float('inf')
        while v != source:
            u = parent[v]
            bottleneck = min(bottleneck, residual[u][v])
            v = u

        # Apply augmentation
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= bottleneck
            residual[v][u] += bottleneck
            flow[u][v] += bottleneck
            v = u

        max_flow += bottleneck

    flow_dict = {u: dict(flow[u]) for u in flow}
    return max_flow, flow_dict
