counts = input().split()
vertex_count = int(counts[0])
edge_count = int(counts[1])
vertex_cover_size = int(counts[2])

existing_edges = set()
for _ in range(edge_count):
    edge = input().split()
    first_v = int(edge[0])
    second_v = int(edge[1])

    # normalize
    if first_v > second_v:
        first_v, second_v = second_v, first_v
    existing_edges.add((first_v, second_v))

missing_edges = []
# every combo of vertexs
for source_vertex in range(vertex_count):
    for target_vertex in range(source_vertex + 1, vertex_count):

        # find the missing edges
        if (source_vertex, target_vertex) not in existing_edges:
            missing_edges.append((source_vertex, target_vertex))

clique_size = vertex_count - vertex_cover_size
print(vertex_count, len(missing_edges), clique_size)
for source_vertex, target_vertex in missing_edges:
    print(source_vertex, target_vertex)
