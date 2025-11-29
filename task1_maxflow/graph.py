"""graph.py
Builds the logistics flow network as a directed graph with capacities.
Nodes: SOURCE, TERM1/TERM2, WAREHOUSES, SHOPS, SINK
Edges defined per assignment.
"""
from collections import defaultdict

def build_logistics_graph():
    graph = defaultdict(dict)

    # Terminals
    terminals = ["Термінал 1", "Термінал 2"]
    warehouses = ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]
    shops = [f"Магазин {i}" for i in range(1, 15)]
    source = "SOURCE"
    sink = "SINK"

    edges = [
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),
        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магагазин 3", 20),
        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]

    # add edges
    for u, v, cap in edges:
        graph[u][v] = cap

    # connect source → terminals
    for t in terminals:
        out_cap = sum(cap for (u, v, cap) in edges if u == t)
        graph[source][t] = out_cap

    # connect shops → sink
    for s in shops:
        in_cap = sum(cap for (u, v, cap) in edges if v == s)
        graph[s][sink] = in_cap

    nodes = [source] + terminals + warehouses + shops + [sink]
    return graph, nodes, source, sink, terminals, warehouses, shops
