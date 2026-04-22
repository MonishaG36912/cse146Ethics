"""
Dijkstra's Algorithm for Single-Source Shortest Paths

PROBLEM: Find the shortest path from a source vertex to all other vertices
in a weighted graph with non-negative edge weights.

ALGORITHM STRATEGY (Greedy with priority queue):
1. Initialize distances: source = 0, all others = infinity
2. Use a priority queue (min-heap) storing (distance, vertex)
3. Repeatedly:
   - Extract vertex with minimum distance
   - For each neighbor, relax the edge (update distance if path is shorter)
   - Add updated neighbor to priority queue
4. Continue until all vertices processed

COMPLEXITY ANALYSIS:
- Time: O((V + E) log V) with binary heap
        O(E + V log V) with Fibonacci heap (theoretical)
- Space: O(V) for distances and priority queue
- Does NOT work with negative edge weights

KEY INSIGHT: Greedy choice property - we always process the closest unvisited vertex
"""

import heapq
from collections import defaultdict

def dijkstra(graph: dict, start: int) -> tuple:
    """
    Dijkstra's algorithm for single-source shortest paths.
    
    Args:
        graph: Adjacency list where graph[u] = [(v, weight), ...]
        start: Starting vertex
    
    Returns:
        Tuple of (distances_dict, predecessor_dict)
        distances[v] = shortest distance from start to v
        predecessor[v] = previous vertex on shortest path to v
    """
    # Initialize distances and predecessors
    distances = defaultdict(lambda: float('inf'))
    distances[start] = 0
    predecessors = {}
    
    # Priority queue: (distance, vertex)
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_dist, u = heapq.heappop(pq)
        
        # Skip if already processed
        if u in visited:
            continue
        
        visited.add(u)
        
        # If this distance is outdated, skip
        if current_dist > distances[u]:
            continue
        
        # Relax edges: check if we can improve paths through u
        if u in graph:
            for v, weight in graph[u]:
                new_dist = distances[u] + weight
                
                # If we found a shorter path to v
                if new_dist < distances[v]:
                    distances[v] = new_dist
                    predecessors[v] = u
                    heapq.heappush(pq, (new_dist, v))
    
    return dict(distances), predecessors


def shortest_path(graph: dict, start: int, end: int) -> tuple:
    """
    Find the shortest path between two specific vertices.
    
    Args:
        graph: Adjacency list
        start: Starting vertex
        end: Ending vertex
    
    Returns:
        Tuple of (distance, path_list)
    """
    distances, predecessors = dijkstra(graph, start)
    
    if distances[end] == float('inf'):
        return float('inf'), []
    
    # Reconstruct path by following predecessors
    path = []
    current = end
    
    while current in predecessors or current == start:
        path.append(current)
        if current == start:
            break
        current = predecessors[current]
    
    path.reverse()
    return distances[end], path


def dijkstra_matrix(adj_matrix: list, start: int) -> tuple:
    """
    Dijkstra using adjacency matrix representation.
    
    Useful for dense graphs.
    
    Complexity: O(V²) without priority queue
    
    Args:
        adj_matrix: n x n matrix where adj_matrix[i][j] = weight or float('inf')
        start: Starting vertex
    
    Returns:
        Tuple of (distances_list, predecessors_list)
    """
    n = len(adj_matrix)
    distances = [float('inf')] * n
    distances[start] = 0
    visited = [False] * n
    predecessors = [-1] * n
    
    for _ in range(n):
        # Find unvisited vertex with minimum distance
        u = -1
        for i in range(n):
            if not visited[i] and (u == -1 or distances[i] < distances[u]):
                u = i
        
        if distances[u] == float('inf'):
            break
        
        visited[u] = True
        
        # Relax edges from u
        for v in range(n):
            if adj_matrix[u][v] != float('inf'):
                new_dist = distances[u] + adj_matrix[u][v]
                if new_dist < distances[v]:
                    distances[v] = new_dist
                    predecessors[v] = u
    
    return distances, predecessors


if __name__ == "__main__":
    print("Dijkstra's Algorithm Tests\n" + "=" * 50)
    
    # Test case 1: Simple graph with adjacency list
    graph = {
        0: [(1, 4), (2, 2)],
        1: [(2, 1), (3, 5)],
        2: [(3, 8), (4, 10)],
        3: [(4, 2)],
        4: []
    }
    
    print(f"\nTest 1: Finding shortest paths from vertex 0")
    distances, predecessors = dijkstra(graph, 0)
    
    print("Shortest distances from vertex 0:")
    for vertex in sorted(distances.keys()):
        print(f"  To {vertex}: {distances[vertex]}")
    
    # Find specific path
    print(f"\nShortest path from 0 to 4:")
    dist, path = shortest_path(graph, 0, 4)
    print(f"  Distance: {dist}")
    print(f"  Path: {' -> '.join(map(str, path))}")
    
    # Test case 2: Using adjacency matrix
    print(f"\nTest 2: Adjacency matrix representation")
    INF = float('inf')
    adj_matrix = [
        [0, 4, 2, INF, INF],
        [INF, 0, 1, 5, INF],
        [INF, INF, 0, 8, 10],
        [INF, INF, INF, 0, 2],
        [INF, INF, INF, INF, 0]
    ]
    
    distances_m, predecessors_m = dijkstra_matrix(adj_matrix, 0)
    print("Shortest distances from vertex 0:")
    for i, dist in enumerate(distances_m):
        print(f"  To {i}: {dist}")
