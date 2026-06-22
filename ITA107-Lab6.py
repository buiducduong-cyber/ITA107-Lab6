import heapq


# ==================================================
# BAI 1 - DIJKSTRA
# ==================================================

def dijkstra(graph, source):
    # ban dau gan vo cung
    distances = {v: float('inf') for v in graph}
    distances[source] = 0

    # luu duong di
    parent = {v: None for v in graph}

    # priority queue
    pq = [(0, source)]
    visited = set()

    while pq:
        current_dist, u = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)

        # duyet cac dinh ke
        for v, w in graph[u]:
            new_dist = distances[u] + w

            if new_dist < distances[v]:
                distances[v] = new_dist
                parent[v] = u

                heapq.heappush(pq, (new_dist, v))

    return distances, parent


def reconstruct_path(parent, source, target):
    path = []
    cur = target

    while cur is not None:
        path.append(cur)
        cur = parent[cur]

    path.reverse()

    if len(path) == 0 or path[0] != source:
        return None

    return path


def test_dijkstra():
    graph = {
        'A': [('B', 4), ('D', 1)],
        'B': [('A', 4), ('C', 2), ('E', 3)],
        'C': [('B', 2), ('F', 5)],
        'D': [('A', 1), ('E', 2)],
        'E': [('D', 2), ('B', 3), ('F', 1)],
        'F': [('E', 1), ('C', 5)]
    }

    distances, parent = dijkstra(graph, 'A')

    print("Bang khoang cach")

    for v in graph:
        print("A ->", v, "=", distances[v])

    print("\nDuong di ngan nhat")

    for v in graph:
        if v != 'A':
            path = reconstruct_path(parent, 'A', v)
            print("A ->", v, ":", path)


# ==================================================
# BAI 2 - UNION FIND (DSU)
# ==================================================

def make_set(vertices):
    parent = {}

    for v in vertices:
        parent[v] = v

    return parent


def find(parent, v):
    while parent[v] != v:
        v = parent[v]

    return v


def union(parent, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)

    if root_a != root_b:
        parent[root_b] = root_a


# DSU toi uu

def make_set_optimized(vertices):
    parent = {}
    size = {}

    for v in vertices:
        parent[v] = v
        size[v] = 1

    return parent, size


def find_optimized(parent, v):
    # path compression
    if parent[v] != v:
        parent[v] = find_optimized(parent, parent[v])

    return parent[v]


def union_optimized(parent, size, a, b):
    root_a = find_optimized(parent, a)
    root_b = find_optimized(parent, b)

    if root_a == root_b:
        return

    # union by size
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a

    parent[root_b] = root_a
    size[root_a] += size[root_b]


def demo_dsu():
    vertices = ['A', 'B', 'C', 'D', 'E']

    # basic
    parent = make_set(vertices)

    union(parent, 'A', 'B')
    union(parent, 'C', 'D')
    union(parent, 'B', 'C')

    print("DSU basic")
    print(parent)

    print("find(B) =", find(parent, 'B'))
    print("find(D) =", find(parent, 'D'))

    print()

    # optimized
    parent2, size = make_set_optimized(vertices)

    union_optimized(parent2, size, 'A', 'B')
    union_optimized(parent2, size, 'B', 'C')

    print("DSU optimized truoc compression")
    print(parent2)

    find_optimized(parent2, 'C')

    print("Sau khi compression")
    print(parent2)


# ==================================================
# BAI 3 - KRUSKAL MST
# ==================================================

def kruskal_mst_basic(vertices, edges):
    # sap xep theo trong so
    edges_sorted = sorted(edges, key=lambda e: e[0])

    parent = make_set(vertices)

    mst = []
    total_weight = 0

    for w, u, v in edges_sorted:

        root_u = find(parent, u)
        root_v = find(parent, v)

        # neu khac nhom thi chon
        if root_u != root_v:
            mst.append((u, v, w))
            total_weight += w
            union(parent, u, v)

        # du canh thi dung
        if len(mst) == len(vertices) - 1:
            break

    return mst, total_weight


def kruskal_mst_optimized(vertices, edges):
    edges_sorted = sorted(edges, key=lambda e: e[0])

    parent, size = make_set_optimized(vertices)

    mst = []
    total_weight = 0

    for w, u, v in edges_sorted:

        if find_optimized(parent, u) != find_optimized(parent, v):
            mst.append((u, v, w))
            total_weight += w
            union_optimized(parent, size, u, v)

        if len(mst) == len(vertices) - 1:
            break

    return mst, total_weight


def test_kruskal():
    vertices = ['A', 'B', 'C', 'D', 'E']

    edges = [
        (1, 'A', 'B'),
        (4, 'A', 'C'),
        (3, 'B', 'C'),
        (2, 'B', 'D'),
        (5, 'C', 'E'),
        (2, 'D', 'E')
    ]

    mst1, total1 = kruskal_mst_basic(vertices, edges)

    print("Kruskal basic")

    for edge in mst1:
        print(edge)

    print("Tong trong so =", total1)

    print()

    mst2, total2 = kruskal_mst_optimized(vertices, edges)

    print("Kruskal optimized")

    for edge in mst2:
        print(edge)

    print("Tong trong so =", total2)


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    print("\n==============================")
    print("BAI 1 - DIJKSTRA")
    print("==============================\n")
    test_dijkstra()

    print("\n==============================")
    print("BAI 2 - UNION FIND DSU")
    print("==============================\n")
    demo_dsu()

    print("\n==============================")
    print("BAI 3 - KRUSKAL MST")
    print("==============================\n")
    test_kruskal()