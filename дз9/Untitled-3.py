def create_adjacency_matrix(edges, directed=True):
    """
    Создаёт матрицу смежности из списка рёбер.

    Параметры:
        edges    — список рёбер, например [("A","B"), ("A","C"), ("B","C")]
        directed — True для ориентированного графа, False для неориентированного

    Возвращает:
        (матрица, словарь имён вершин в индексы)
    """
    vertices = []
    for u, v in edges:
        if u not in vertices:
            vertices.append(u)
        if v not in vertices:
            vertices.append(v)

    index = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)

    matrix = [[0] * n for _ in range(n)]

    for u, v in edges:
        matrix[index[u]][index[v]] = 1
        if not directed:
            matrix[index[v]][index[u]] = 1

    return matrix, index


def add_vertex(matrix, index, vertex):
    """Добавляет вершину: расширяет матрицу и словарь индексов."""
    if vertex in index:
        return matrix, index 
    index[vertex] = len(index)
    n = len(matrix)
    for row in matrix:
        row.append(0)
    matrix.append([0] * (n + 1))
    return matrix, index


def add_edge(matrix, index, u, v, directed=True):
    """Добавляет ребро u → v. Вершины создаются автоматически, если их нет."""
    if u not in index:
        matrix, index = add_vertex(matrix, index, u)
    if v not in index:
        matrix, index = add_vertex(matrix, index, v)

    matrix[index[u]][index[v]] = 1
    if not directed:
        matrix[index[v]][index[u]] = 1

    return matrix, index


def print_matrix(matrix, index):
    """Красивый вывод с заголовками."""
    names = sorted(index, key=lambda v: index[v])
    print("    " + "  ".join(f"{v:>4}" for v in names))
    for name, row in zip(names, matrix):
        print(f"{name:>4}  " + "  ".join(f"{x:>4}" for x in row))


edges = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")]
matrix, index = create_adjacency_matrix(edges)
print_matrix(matrix, index)
print()

matrix, index = add_vertex(matrix, index, "E")
print("После add_vertex('E'):")
print_matrix(matrix, index)
print()

matrix, index = add_edge(matrix, index, "D", "E")
matrix, index = add_edge(matrix, index, "E", "F")  
print("После add_edge:")
print_matrix(matrix, index)