pending_input_tokens = []


def read_next_int():
    # refill buffer from stdin while skipping blank lines
    while not pending_input_tokens:
        pending_input_tokens.extend(reversed(input().split()))
    return int(pending_input_tokens.pop())


vertex_count = read_next_int()
edge_count = read_next_int()

adjacency_sets = [set() for _ in range(vertex_count)]
for _ in range(edge_count):
    first_vertex = read_next_int()
    second_vertex = read_next_int()
    adjacency_sets[first_vertex].add(second_vertex)
    adjacency_sets[second_vertex].add(first_vertex)

test_cycle_count = read_next_int()
for _ in range(test_cycle_count):
    proposed_cycle = [read_next_int() for _ in range(vertex_count)]
    visited_vertices = set(proposed_cycle)
    is_valid_cycle = len(visited_vertices) == vertex_count and all(
        0 <= vertex_id < vertex_count for vertex_id in visited_vertices
    )

    if is_valid_cycle:
        for cycle_position in range(vertex_count):
            current_vertex = proposed_cycle[cycle_position]
            # wrap around to the starting vertex at the end of the cycle
            next_vertex = proposed_cycle[(cycle_position + 1) % vertex_count]
            if next_vertex not in adjacency_sets[current_vertex]:
                is_valid_cycle = False
                break

    print("YES" if is_valid_cycle else "NO")
