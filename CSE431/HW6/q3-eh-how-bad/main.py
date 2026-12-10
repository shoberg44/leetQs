vert_and_edges = input().split()
vertex_count = int(vert_and_edges[0])
edge_count = int(vert_and_edges[1])

# construct adjacency set
adjacency_sets = [set() for _ in range(vertex_count)]
for _ in range(edge_count):
    edge = input().split()
    first_vertex = int(edge[0])
    second_vertex = int(edge[1])
    # add to the vertex's sets
    adjacency_sets[first_vertex].add(second_vertex)
    adjacency_sets[second_vertex].add(first_vertex)

# construct the canadate cycles
test_cycle_count = int(input())
for _ in range(test_cycle_count):
    path = input().split()
    proposed_cycle = []
    for vertex in path:
        proposed_cycle.append(int(vertex))

    # basic sanity checks to ensure a unique set of steps
    visited_vertices = set(proposed_cycle)
    is_valid_cycle = True
    if len(proposed_cycle) != vertex_count:
        is_valid_cycle = False
    elif len(visited_vertices) != vertex_count:
        is_valid_cycle = False
    else:
        for vertex_id in visited_vertices:
            if not (0 <= vertex_id < vertex_count):
                is_valid_cycle = False
                break

    if is_valid_cycle:
        for position in range(vertex_count):
            current_vertex = proposed_cycle[position]
            # wraps around to the starting vertex at end of cycle
            next_vertex = proposed_cycle[(position + 1) % vertex_count]
            if next_vertex not in adjacency_sets[current_vertex]:
                is_valid_cycle = False
                break

    if is_valid_cycle:
        print("YES")
    else:
        print("NO")