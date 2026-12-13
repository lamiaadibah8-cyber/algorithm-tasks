import heapq

BUILDINGS = ["A", "B", "C", "D", "E"]
CABLES = [
    ("A", "B", 4),
    ("A", "C", 3),
    ("B", "C", 2),
    ("B", "D", 5),
    ("C", "D", 3),
    ("C", "E", 6),
    ("D", "E", 2),
]


class DisjointSet:
    def __init__(self, nodes):
        self.leader = {node: node for node in nodes}

    def root_of(self, node):
        while self.leader[node] != node:
            self.leader[node] = self.leader[self.leader[node]]
            node = self.leader[node]
        return node

    def merge(self, first, second):
        r1 = self.root_of(first)
        r2 = self.root_of(second)
        if r1 == r2:
            return False
        self.leader[r1] = r2
        return True


def run_kruskal(nodes, edges):
    dsu = DisjointSet(nodes)
    mst_edges = []
    cost_sum = 0

    for src, dst, weight in sorted(edges, key=lambda edge: edge[2]):
        if dsu.merge(src, dst):
            mst_edges.append((src, dst, weight))
            cost_sum += weight

    return mst_edges, cost_sum


def run_prim(nodes, edges):
    if not nodes:
        return [], 0

    adjacency = {node: [] for node in nodes}
    for src, dst, weight in edges:
        adjacency[src].append((weight, dst))
        adjacency[dst].append((weight, src))

    start_node = nodes[0]
    in_tree = {start_node}
    candidates = [(w, start_node, nbr) for w, nbr in adjacency[start_node]]
    heapq.heapify(candidates)

    mst_edges = []
    cost_sum = 0

    while candidates and len(in_tree) < len(nodes):
        weight, src, dst = heapq.heappop(candidates)
        if dst in in_tree:
            continue

        in_tree.add(dst)
        mst_edges.append((src, dst, weight))
        cost_sum += weight

        for next_w, next_nbr in adjacency[dst]:
            if next_nbr not in in_tree:
                heapq.heappush(candidates, (next_w, dst, next_nbr))

    return mst_edges, cost_sum


k_edges, k_total = run_kruskal(BUILDINGS, CABLES)
p_edges, p_total = run_prim(BUILDINGS, CABLES)

print("Kruskal:", k_edges)
print("Total cost:", k_total)

print("\nPrim:", p_edges)
print("Total cost:", p_total)