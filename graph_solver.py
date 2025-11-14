"""
Graph Theory Solver - Based on 2nd Year Baccalaureate Problems
Implements various graph algorithms and representations
"""

from collections import deque, defaultdict
from typing import List, Dict, Set, Tuple, Optional
import heapq


class Graph:
    """Graph representation with multiple algorithms"""

    def __init__(self, vertices: int, directed: bool = False):
        """
        Initialize graph
        Args:
            vertices: Number of vertices
            directed: Whether the graph is directed
        """
        self.V = vertices
        self.directed = directed
        self.adj_list = defaultdict(list)
        self.adj_matrix = [[0] * vertices for _ in range(vertices)]
        self.edges = []

    def add_edge(self, u: int, v: int, weight: int = 1):
        """Add an edge to the graph"""
        self.adj_list[u].append((v, weight))
        self.adj_matrix[u][v] = weight
        self.edges.append((u, v, weight))

        if not self.directed:
            self.adj_list[v].append((u, weight))
            self.adj_matrix[v][u] = weight

    def display_adjacency_matrix(self):
        """Display the adjacency matrix"""
        print("\nMatrice d'adjacence (Adjacency Matrix):")
        print("   ", end="")
        for i in range(self.V):
            print(f"{i:3}", end=" ")
        print()

        for i in range(self.V):
            print(f"{i:2}:", end=" ")
            for j in range(self.V):
                print(f"{self.adj_matrix[i][j]:3}", end=" ")
            print()

    def display_adjacency_list(self):
        """Display the adjacency list"""
        print("\nListe d'adjacence (Adjacency List):")
        for vertex in range(self.V):
            neighbors = self.adj_list[vertex]
            if neighbors:
                print(f"{vertex}: ", end="")
                print(" -> ".join([f"{v}(w:{w})" for v, w in neighbors]))
            else:
                print(f"{vertex}: (no neighbors)")

    def bfs(self, start: int) -> List[int]:
        """
        Breadth-First Search (Parcours en largeur)
        Returns the order of visited vertices
        """
        visited = [False] * self.V
        queue = deque([start])
        visited[start] = True
        result = []

        while queue:
            vertex = queue.popleft()
            result.append(vertex)

            for neighbor, _ in self.adj_list[vertex]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        return result

    def dfs(self, start: int) -> List[int]:
        """
        Depth-First Search (Parcours en profondeur)
        Returns the order of visited vertices
        """
        visited = [False] * self.V
        result = []

        def dfs_util(v):
            visited[v] = True
            result.append(v)

            for neighbor, _ in self.adj_list[v]:
                if not visited[neighbor]:
                    dfs_util(neighbor)

        dfs_util(start)
        return result

    def dijkstra(self, start: int) -> Tuple[List[int], List[Optional[int]]]:
        """
        Dijkstra's algorithm for shortest path
        Returns: (distances, previous vertices)
        """
        distances = [float('inf')] * self.V
        distances[start] = 0
        previous = [None] * self.V
        pq = [(0, start)]
        visited = set()

        while pq:
            dist, u = heapq.heappop(pq)

            if u in visited:
                continue

            visited.add(u)

            for v, weight in self.adj_list[u]:
                if v not in visited:
                    new_dist = distances[u] + weight
                    if new_dist < distances[v]:
                        distances[v] = new_dist
                        previous[v] = u
                        heapq.heappush(pq, (new_dist, v))

        return distances, previous

    def get_shortest_path(self, start: int, end: int) -> Tuple[List[int], int]:
        """Get shortest path from start to end using Dijkstra"""
        distances, previous = self.dijkstra(start)

        if distances[end] == float('inf'):
            return [], float('inf')

        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()
        return path, distances[end]

    def is_connected(self) -> bool:
        """Check if the graph is connected"""
        if self.V == 0:
            return True

        visited = self.bfs(0)
        return len(visited) == self.V

    def find_degree(self, vertex: int) -> Dict[str, int]:
        """Find the degree of a vertex"""
        out_degree = len(self.adj_list[vertex])

        if self.directed:
            in_degree = sum(1 for v in range(self.V)
                          for neighbor, _ in self.adj_list[v]
                          if neighbor == vertex)
            return {"in_degree": in_degree, "out_degree": out_degree}
        else:
            return {"degree": out_degree}

    def degree_sequence(self) -> List[int]:
        """Get the degree sequence of the graph"""
        degrees = []
        for v in range(self.V):
            degree_info = self.find_degree(v)
            degrees.append(degree_info.get("degree", degree_info.get("out_degree", 0)))
        return sorted(degrees, reverse=True)

    def has_euler_path(self) -> bool:
        """Check if graph has an Eulerian path"""
        if not self.is_connected():
            return False

        odd_degree_count = 0
        for v in range(self.V):
            degree_info = self.find_degree(v)
            degree = degree_info.get("degree", 0)
            if degree % 2 == 1:
                odd_degree_count += 1

        return odd_degree_count == 0 or odd_degree_count == 2

    def has_euler_circuit(self) -> bool:
        """Check if graph has an Eulerian circuit"""
        if not self.is_connected():
            return False

        for v in range(self.V):
            degree_info = self.find_degree(v)
            degree = degree_info.get("degree", 0)
            if degree % 2 == 1:
                return False

        return True

    def kruskal_mst(self) -> Tuple[List[Tuple[int, int, int]], int]:
        """
        Kruskal's algorithm for Minimum Spanning Tree
        Returns: (edges in MST, total weight)
        """
        parent = list(range(self.V))
        rank = [0] * self.V

        def find(v):
            if parent[v] != v:
                parent[v] = find(parent[v])
            return parent[v]

        def union(u, v):
            root_u = find(u)
            root_v = find(v)

            if root_u != root_v:
                if rank[root_u] < rank[root_v]:
                    parent[root_u] = root_v
                elif rank[root_u] > rank[root_v]:
                    parent[root_v] = root_u
                else:
                    parent[root_v] = root_u
                    rank[root_u] += 1
                return True
            return False

        sorted_edges = sorted(self.edges, key=lambda x: x[2])
        mst = []
        total_weight = 0

        for u, v, weight in sorted_edges:
            if union(u, v):
                mst.append((u, v, weight))
                total_weight += weight
                if len(mst) == self.V - 1:
                    break

        return mst, total_weight


def create_example_graph_1():
    """Example graph from typical 2Bac problems"""
    g = Graph(6, directed=False)

    # Adding edges (adjust based on actual problem)
    g.add_edge(0, 1, 2)
    g.add_edge(0, 2, 4)
    g.add_edge(1, 2, 1)
    g.add_edge(1, 3, 7)
    g.add_edge(2, 3, 3)
    g.add_edge(2, 4, 5)
    g.add_edge(3, 4, 2)
    g.add_edge(3, 5, 1)
    g.add_edge(4, 5, 4)

    return g


def create_example_graph_2():
    """Another example graph"""
    g = Graph(5, directed=False)

    g.add_edge(0, 1, 1)
    g.add_edge(0, 2, 3)
    g.add_edge(1, 2, 1)
    g.add_edge(1, 3, 5)
    g.add_edge(2, 3, 2)
    g.add_edge(2, 4, 4)
    g.add_edge(3, 4, 1)

    return g


def main():
    print("=" * 60)
    print("GRAPH THEORY SOLVER - 2nd Year Baccalaureate")
    print("Résolution des problèmes de graphes")
    print("=" * 60)

    # Example 1
    print("\n" + "=" * 60)
    print("EXEMPLE 1 - Graphe à 6 sommets")
    print("=" * 60)

    g1 = create_example_graph_1()

    g1.display_adjacency_matrix()
    g1.display_adjacency_list()

    print("\n--- Parcours (Traversals) ---")
    print(f"BFS depuis sommet 0: {g1.bfs(0)}")
    print(f"DFS depuis sommet 0: {g1.dfs(0)}")

    print("\n--- Degrés des sommets (Vertex Degrees) ---")
    for v in range(g1.V):
        degree_info = g1.find_degree(v)
        print(f"Sommet {v}: {degree_info}")

    print(f"\nSéquence de degrés: {g1.degree_sequence()}")

    print("\n--- Connectivité (Connectivity) ---")
    print(f"Le graphe est connexe: {g1.is_connected()}")
    print(f"A un chemin eulérien: {g1.has_euler_path()}")
    print(f"A un circuit eulérien: {g1.has_euler_circuit()}")

    print("\n--- Plus court chemin (Shortest Path) - Dijkstra ---")
    start, end = 0, 5
    path, distance = g1.get_shortest_path(start, end)
    print(f"Plus court chemin de {start} à {end}: {' -> '.join(map(str, path))}")
    print(f"Distance: {distance}")

    print("\n--- Distances depuis sommet 0 ---")
    distances, _ = g1.dijkstra(0)
    for v, dist in enumerate(distances):
        print(f"Distance 0 -> {v}: {dist if dist != float('inf') else 'INF'}")

    print("\n--- Arbre Couvrant Minimal (MST) - Kruskal ---")
    mst, total_weight = g1.kruskal_mst()
    print("Arêtes dans le MST:")
    for u, v, weight in mst:
        print(f"  {u} -- {v} (poids: {weight})")
    print(f"Poids total du MST: {total_weight}")

    # Example 2
    print("\n" + "=" * 60)
    print("EXEMPLE 2 - Graphe à 5 sommets")
    print("=" * 60)

    g2 = create_example_graph_2()

    g2.display_adjacency_matrix()
    g2.display_adjacency_list()

    print("\n--- Plus court chemin (Shortest Path) ---")
    start, end = 0, 4
    path, distance = g2.get_shortest_path(start, end)
    print(f"Plus court chemin de {start} à {end}: {' -> '.join(map(str, path))}")
    print(f"Distance: {distance}")

    print("\n--- Arbre Couvrant Minimal (MST) ---")
    mst, total_weight = g2.kruskal_mst()
    print("Arêtes dans le MST:")
    for u, v, weight in mst:
        print(f"  {u} -- {v} (poids: {weight})")
    print(f"Poids total du MST: {total_weight}")

    print("\n" + "=" * 60)
    print("EXERCICE INTERACTIF")
    print("=" * 60)
    print("\nVous pouvez créer votre propre graphe:")
    print("graph = Graph(nombre_sommets, directed=False)")
    print("graph.add_edge(u, v, poids)")
    print("\nPuis utiliser les méthodes:")
    print("- graph.bfs(start)")
    print("- graph.dfs(start)")
    print("- graph.dijkstra(start)")
    print("- graph.get_shortest_path(start, end)")
    print("- graph.kruskal_mst()")
    print("- graph.has_euler_path()")
    print("- graph.is_connected()")


if __name__ == "__main__":
    main()
