list_nodes = ['A','B','C','D','E','F','G','Z']

original_distance = {
    'A': {'B':3, 'C':2,},
    'B': {'A':3, 'D':2, 'F':4},
    'C': {'A': 2, 'D':3, 'E':1},
    'D': {'C':3,'E':1,'G':3, 'Z':4,'F':2, 'B':2},
    'E': {'C':1,'D':1,'G':2,'Z':5},
    'F': {'B':4, 'Z':1, 'D':2},
    'G': {'E':2, 'Z':3, 'D':3},
    'Z': {'G':3, 'F':1, 'D':4, 'E':5}
}

distance = {}
next_node = {}

for ni in list_nodes:
    distance[ni] = {}
    next_node[ni] = {}
    for nj in list_nodes:
        if ni == nj:
            distance[ni][nj] = 0
            next_node[ni][nj] = None
        elif nj in original_distance.get(ni,{}):
            distance[ni][nj] = original_distance[ni][nj]
            next_node[ni][nj] = nj
        else:
            distance[ni][nj] = float('inf')
            next_node[ni][nj] = None

for nk in list_nodes:
    for ni in list_nodes:
        for nj in list_nodes:
            if distance[ni][nj] > distance[ni][nk] + distance[nk][nj]:
                distance[ni][nj] = distance[ni][nk] + distance[nk][nj]
                next_node[ni][nj] = next_node[ni][nk]

def getPath(start,end):
    if next_node[start][end] is None:
        return []
    path = [start]
    while start != end:
        start = next_node[start][end]
        path.append(start)
    return path

path_a_z = getPath('A','Z')
print("Path from A to Z:", path_a_z)
print("Distance from A to Z:", distance['A']['Z'])
print("All distances:", distance)
