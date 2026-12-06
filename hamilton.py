# Hamiltonian Circuit using Backtracking

def is_safe(v, pos, path, graph):
    if v in path:
        return False
    if graph[path[pos-1]][v] == 0:
        return False
    return True

def hamilton_util(graph, path, pos, n):
    if pos == n:
        if graph[path[pos-1]][path[0]] == 1:
            return True
        else:
            return False
    for v in range(1, n):
        if is_safe(v, pos, path, graph):
            path[pos] = v
            if hamilton_util(graph, path, pos+1, n):
                return True
            path[pos] = -1
    return False

def hamilton_circuit(graph):
    n = len(graph)
    path = [-1] * n
    path[0] = 0
    if hamilton_util(graph, path, 1, n) == False:
        print("No Hamiltonian Circuit exists")
        return False
    print("Hamiltonian Circuit Found:")
    print(path + [path[0]])
    return True

graph = [
    [0, 1, 0, 1, 0],
    [1, 0, 1, 1, 1],
    [0, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [0, 1, 1, 1, 0]
]
hamilton_circuit(graph)
