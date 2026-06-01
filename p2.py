from queue import Queue

def bfs(input_graph, source):
    Q = Queue()
    visited_vertices = list()

    Q.put(source)
    visited_vertices.append(source)

    while not Q.empty():
        vertex = Q.get()
        print(vertex, end=" ")

        for u in input_graph[vertex]:
            if u not in visited_vertices:   # Correct condition
                Q.put(u)
                visited_vertices.append(u)

print("BFS")

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A'],
    'D': ['B'],
    'E': ['B']
}

bfs(graph, "A")