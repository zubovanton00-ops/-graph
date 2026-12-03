class DirectedGraph:
    def __init__(self):
        self.adj = {}  

    def add_vertex(self, v):
        """Добавляет вершину. Если уже есть — ничего не меняет."""
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        """Добавляет ребро из u в v. Автоматически создаёт вершины, если их нет."""
        if u not in self.adj:
            self.add_vertex(u)
        if v not in self.adj:
            self.add_vertex(v)
        if v not in self.adj[u]:  
            self.adj[u].append(v)

    def __str__(self):
        return "\n".join(f"{u} -> {neighbors}" for u, neighbors in self.adj.items())

g = DirectedGraph()

g.add_vertex("A")
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "C")
g.add_edge("C", "D")   
g.add_edge("C", "A")   

print(g)
print()

print("Вершина D есть?", "D" in g.adj)       
print("Вершина E есть?", "E" in g.adj)      
g.add_vertex("A")                             
print("Соседи A:", g.adj["A"])                 