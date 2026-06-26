import heapq
import math
coords = {
    "Durg Railway Station": (21.1905, 81.2849),
    "Civil Lines": (21.2000, 81.2800),
    "Supela": (21.2100, 81.3300),
    "Padmanabhpur": (21.1950, 81.2900),
    "Pulgaon": (21.1850, 81.3000),
    "Borsi": (21.1800, 81.3200),
    "Power House": (21.2300, 81.3400),
    "Nehru Nagar": (21.2200, 81.3000),
    "Smriti Nagar": (21.2400, 81.3200),
    "Bhilai Steel Plant": (21.2500, 81.3600)
}
def heuristic(a, b):
    x1, y1 = coords[a]
    x2, y2 = coords[b]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2) * 50
def astar(graph, start, end):
    pq = [(0, start)]
    g_cost = {start: 0}
    parent = {}
    visited = set()
    nodes = 0
    while pq:
        _, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        nodes += 1
        if node == end:
            break
        for neighbor, weight in graph.get(node, {}).items():
            new_cost = g_cost[node] + weight
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, end)
                heapq.heappush(pq, (priority, neighbor))
                parent[neighbor] = node
    if end not in g_cost:
        return [], float('inf'), nodes
    path = []
    cur = end
    while cur in parent:
        path.append(cur)
        cur = parent[cur]
    path.append(start)
    path.reverse()
    return path, g_cost[end], nodes
