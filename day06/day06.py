import sys
import networkx as nx
import numpy.linalg as la

with open(sys.argv[1], "r") as file:
    lines = file.read().splitlines()

# input
coordinates = [47+30j, 29+59j, 56+35j]
target = '2026'
# test
if 'test' in sys.argv[1]:
    coordinates = [11+20j, 10+22j, 12+20j]
    target = '7'

connections = nx.Graph()
for line in lines:
    conn = line.split('-')
    connections.add_edges_from([(conn[0], c) for c in conn[1].split(',')])


def get_coordinates(graph, coordinates, target) -> str:
    corners = []
    for node in graph:
        if len(corners) >= 2:
            break
        if len(graph[node]) != 2 or node == target:
            continue
        corners.append(nx.shortest_path_length(connections, source=node))

    row = lambda x: [corners[0][x], corners[1][x], 1]
    target_coord = la.solve([row(a) for a in '123'], coordinates) @ row(target)

    return f"{int(target_coord.real)},{int(target_coord.imag)}"

print(f"part1 - center: {nx.center(connections)}")
print(f"part 2 - coordinates {target}: {get_coordinates(connections, coordinates, target)}")
