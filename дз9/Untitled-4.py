def create_adjacency_list(edges, directed=True):
    """
    Создаёт список смежности из списка рёбер.

    Параметры:
        edges    — список рёбер, например [("A","B"), ("B","C")]
        directed — True для ориентированного графа, False для неориентированного

    Возвращает:
        словарь {вершина: [соседи]}
    """
    adj = {}

    for u, v in edges:
        if u not in adj:
            adj[u] = []
        if v not in adj:
            adj[v] = []
        if v not in adj[u]:
            adj[u].append(v)
        if not directed:
            if u not in adj[v]:
                adj[v].append(u)

    return adj


def add_vertex(adj, vertex):
    """Добавляет вершину. Если уже есть — ничего не меняет."""
    if vertex not in adj:
        adj[vertex] = []
    return adj


def add_edge(adj, u, v, directed=True):
    """Добавляет ребро u → v. Вершины создаются автоматически, если их нет."""
    add_vertex(adj, u)
    add_vertex(adj, v)

    if v not in adj[u]:
        adj[u].append(v)
    if not directed:
        if u not in adj[v]:
            adj[v].append(u)

    return adj


def print_adjacency_list(adj):
    """Красивый вывод списка смежности."""
    for vertex, neighbors in adj.items():
        print(f"{vertex} -> {neighbors if neighbors else '[] (нет исходящих рёбер)'}")


edges = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")]
adj = create_adjacency_list(edges)
print("Список смежности из рёбер:")
print_adjacency_list(adj)
print()

adj = add_vertex(adj, "E")
print("После add_vertex('E'):")
print_adjacency_list(adj)
print()

adj = add_edge(adj, "D", "E")
adj = add_edge(adj, "E", "F")  
adj = add_edge(adj, "A", "B")   
print("После add_edge:")
print_adjacency_list(adj)