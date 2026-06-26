import heapq
def dijkstra(graph, start, end):
    pq = [(0, start)]
    visited = set()
    parent = {}
    cost = {start: 0}
    nodes = 0
    while pq:
        curr_cost, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        nodes += 1
        if node == end:
            break
        for neighbor, weight in graph.get(node, {}).items():
            new_cost = curr_cost + weight
            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor))
                parent[neighbor] = node
    if end not in cost:
        return [], float('inf'), nodes
    path = []
    cur = end
    while cur in parent:
        path.append(cur)
        cur = parent[cur]
    path.append(start)
    path.reverse()
    return path, cost[end], nodes
