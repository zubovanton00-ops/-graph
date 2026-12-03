class DirectedGraph:
    def __init__(self):
        self.adj = {} 

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        if u not in self.adj:
            self.add_vertex(u)
        if v not in self.adj:
            self.add_vertex(v)
        if v not in self.adj[u]:
            self.adj[u].append(v)

    def __str__(self):
        return "\n".join(f"{u} -> {neighbors}" for u, neighbors in self.adj.items())


from collections import deque

def bfs_directed(graph, start):
    """Обход ориентированного графа в ширину. Возвращает порядок обхода."""
    if start not in graph.adj:
        return []

    visited = {start}
    queue = deque([start])
    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)
        for neighbor in graph.adj[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


g = DirectedGraph()
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "C")
g.add_edge("C", "D")
g.add_edge("C", "A") 

print("Граф:")
print(g)
print()

print("BFS из A:", bfs_directed(g, "A")) 
print("BFS из D:", bfs_directed(g, "D"))  