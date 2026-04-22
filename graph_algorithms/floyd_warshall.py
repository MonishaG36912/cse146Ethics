"""
Floyd-Warshall Algorithm for All-Pairs Shortest Paths

PROBLEM: Find shortest paths between all pairs of vertices in a weighted graph.
Works with both positive and negative edge weights (but no negative cycles).

ALGORITHM STRATEGY (Dynamic Programming on graphs):
1. Initialize distance matrix with direct edge weights
2. For each intermediate vertex k (0 to n-1):
   For each pair (i, j):
       dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
3. This checks: can we improve path from i to j by going through k?

KEY INSIGHT: This is essentially a DP algorithm where we gradually extend
the set of allowed intermediate vertices from {0} to {0,...,k}

COMPLEXITY ANALYSIS:
- Time: O(V³) - three nested loops over vertices
- Space: O(V²) for distance matrix
- Works with negative weights (but not negative cycles)
- Good for dense graphs or when we need all-pairs distances
- For sparse graphs with non-negative weights, running Dijkstra V times is better
"""

def floyd_warshall(adj_matrix: list) -> list:
    """
    Floyd-Warshall algorithm for all-pairs shortest paths.
    
    DP Formulation:
    Let dist[i][j] = shortest distance from i to j
    
    Base case: dist[i][j] = adj_matrix[i][j]
    
    Recurrence (for intermediate vertex k):
    dist_k[i][j] = min(dist_{k-1}[i][j], dist_{k-1}[i][k] + dist_{k-1}[k][j])
    
    Answer: dist_n[i][j] for all pairs (i,j)
    
    Args:
        adj_matrix: n x n matrix where adj_matrix[i][j] = weight or float('inf')
    
    Returns:
        Shortest distance matrix where result[i][j] = shortest path i to j
    """
    n = len(adj_matrix)
    
    # Initialize distance matrix (deep copy to avoid modifying input)
    dist = [row[:] for row in adj_matrix]
    
    # Floyd-Warshall main algorithm
    # For each intermediate vertex k
    for k in range(n):
        # For each source vertex i
        for i in range(n):
            # For each destination vertex j
            for j in range(n):
                # Relax distance through intermediate vertex k
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    
    return dist


def floyd_warshall_with_path(adj_matrix: list) -> tuple:
    """
    Floyd-Warshall with path reconstruction capability.
    
    By maintaining a "next" matrix, we can reconstruct the actual paths.
    
    Args:
        adj_matrix: Adjacency matrix
    
    Returns:
        Tuple of (distance_matrix, next_matrix)
        next_matrix[i][j] = next vertex on shortest path from i to j
    """
    n = len(adj_matrix)
    
    # Initialize distance and path matrices
    dist = [row[:] for row in adj_matrix]
    next_vertex = [[None] * n for _ in range(n)]
    
    # Initialize next matrix
    for i in range(n):
        for j in range(n):
            if i != j and adj_matrix[i][j] != float('inf'):
                next_vertex[i][j] = j
    
    # Floyd-Warshall algorithm
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    new_dist = dist[i][k] + dist[k][j]
                    if new_dist < dist[i][j]:
                        dist[i][j] = new_dist
                        next_vertex[i][j] = next_vertex[i][k]
    
    return dist, next_vertex


def reconstruct_path(i: int, j: int, next_matrix: list) -> list:
    """
    Reconstruct the actual path from i to j using next_matrix.
    
    Args:
        i: Start vertex
        j: End vertex
        next_matrix: Matrix from floyd_warshall_with_path
    
    Returns:
        List representing the shortest path from i to j
    """
    if next_matrix[i][j] is None:
        return []
    
    path = [i]
    current = i
    
    while current != j:
        current = next_matrix[current][j]
        path.append(current)
    
    return path


def detect_negative_cycle(adj_matrix: list) -> bool:
    """
    Detect if there's a negative-weight cycle in the graph.
    
    After Floyd-Warshall, if dist[i][i] < 0 for any vertex i,
    there's a negative cycle reachable from i.
    
    Args:
        adj_matrix: Adjacency matrix
    
    Returns:
        True if negative cycle exists, False otherwise
    """
    dist = floyd_warshall(adj_matrix)
    
    for i in range(len(dist)):
        if dist[i][i] < 0:
            return True
    
    return False


if __name__ == "__main__":
    print("Floyd-Warshall Algorithm Tests\n" + "=" * 50)
    
    # Test case 1: Simple graph
    INF = float('inf')
    adj_matrix = [
        [0, 3, INF, 7],
        [8, 0, 2, INF],
        [5, INF, 0, 1],
        [2, INF, INF, 0]
    ]
    
    print("\nTest 1: 4-vertex graph")
    print("Input adjacency matrix:")
    for row in adj_matrix:
        print(f"  {row}")
    
    dist, next_m = floyd_warshall_with_path(adj_matrix)
    
    print("\nShortest distances between all pairs:")
    for i in range(len(dist)):
        for j in range(len(dist)):
            print(f"  {i} -> {j}: {dist[i][j]}", end="")
            if dist[i][j] != INF:
                path = reconstruct_path(i, j, next_m)
                print(f" (path: {' -> '.join(map(str, path))})")
            else:
                print(" (unreachable)")
    
    # Test case 2: Check for negative cycles
    print("\nTest 2: Negative cycle detection")
    adj_with_cycle = [
        [0, -1, 4],
        [INF, 0, 3],
        [INF, 1, 0]
    ]
    
    has_cycle = detect_negative_cycle(adj_with_cycle)
    print(f"Graph with potential negative cycle: {has_cycle}")
    
    # Verify distances computed correctly
    print("\nTest 3: Verification")
    dist_simple = floyd_warshall(adj_matrix)
    print("Shortest path 0->3:", dist_simple[0][3], "(expected: 6)")
    print("✓ PASS" if dist_simple[0][3] == 6 else "✗ FAIL")
