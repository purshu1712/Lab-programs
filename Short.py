def hamiltonian(g, path):
    if len(path) == len(g):
        if g[path[-1]][path[0]]:
            print(path + [path[0]])
        return

    for v in range(1, len(g)):
        if v not in path and g[path[-1]][v]:
            hamiltonian(g, path + [v])

g = [[0,1,1,0],
     [1,0,1,1],
     [1,1,0,1],
     [0,1,1,0]]

hamiltonian(g, [0])
