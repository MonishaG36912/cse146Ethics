"""
Minimum Spanning Tree - Kruskal's Algorithm

PROBLEM: Find a subset of edges that connects all vertices with minimum total weight.
A spanning tree of a connected graph is a connected acyclic subgraph that includes all vertices.

EXAMPLES:
- 4 vertices, 5 edges forming a connected graph
- MST will have exactly 3 edges (n-1 for n vertices)

ALGORITHM STRATEGY (Greedy):
1. Sort all edges by weight in ascending order
2. Initialize a union-find data structure
3. For each edge in sorted order:
   - If it connects two different components, add it to MST
   - Otherwise, skip it (would create a cycle)
4. Stop when we have n-1 edges

COMPLEXITY ANALYSIS:
- Time: O(E log E + E α(V)) where α is inverse Ackermann (nearly constant)
        E log E dominates, so effectively O(E log E)
- Space: O(V + E) for adjacency list and union-find
- Better than Prim's for sparse graphs
"""

class UnionFind:
    """Union-Find (Disjoint Set Union) data structure for Kruskal's algorithm."""
    
    def __init__(self, n):
        """
        Initialize union-find with n elements.
        
        Args:
            n: Number of elements (vertices)
        """
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x: int) -> int:
        """
        Find the representative (root) of the set containing x.
        
        Uses path compression for optimization.
        
        Complexity: O(α(n)) amortized, effectively O(1)
        
        Args:
            x: Element to find
        
        Returns:
            Representative of the set
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]
    
    def union(self, x: int, y: int) -> bool:
        """
        Union the sets containing x and y.
        
        Uses union by rank for optimization.
        
        Complexity: O(α(n)) amortized
        
        Args:
            x: First element
            y: Second element
        
        Returns:
            True if union was performed (different sets), False if already same set
        """
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False  # Already in same set
        
        # Union by rank: attach smaller tree under larger tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True


def kruskal_mst(n: int, edges: list) -> list:
    """
    Kruskal's algorithm for Minimum Spanning Tree.
    
    Args:
        n: Number of vertices (labeled 0 to n-1)
        edges: List of (weight, u, v) tuples representing edges
    
    Returns:
        List of (weight, u, v) tuples that form the MST
    """
    # Sort edges by weight
    edges.sort()
    
    uf = UnionFind(n)
    mst = []
    total_weight = 0
    
    for weight, u, v in edges:
        # If u and v are in different components
        if uf.union(u, v):
            mst.append((weight, u, v))
            total_weight += weight
            
            # MST has exactly n-1 edges
            if len(mst) == n - 1:
                break
    
    return mst, total_weight


if __name__ == "__main__":
    print("Kruskal's MST Algorithm Tests\n" + "=" * 50)
    
    # Test case 1: Simple 4-vertex graph
    n = 4
    edges = [
        (1, 0, 1),
        (4, 0, 2),
        (2, 1, 2),
        (6, 1, 3),
        (3, 2, 3),
    ]
    
    print(f"\nTest 1: 4-vertex graph")
    print(f"Vertices: 0, 1, 2, 3")
    print(f"Edges: {edges}")
    
    mst, total = kruskal_mst(n, edges)
    
    print(f"\nMinimum Spanning Tree:")
    for weight, u, v in mst:
        print(f"  ({u}, {v}) - weight: {weight}")
    print(f"Total weight: {total}")
    print(f"Number of edges: {len(mst)} (expected {n-1})")
    
    # Test case 2: Larger graph
    n2 = 6
    edges2 = [
        (4, 0, 1),
        (2, 0, 3),
        (1, 1, 2),
        (2, 1, 3),
        (10, 2, 4),
        (2, 3, 4),
        (6, 4, 5),
    ]
    
    print(f"\nTest 2: 6-vertex graph")
    mst2, total2 = kruskal_mst(n2, edges2)
    
    print(f"Minimum Spanning Tree:")
    for weight, u, v in mst2:
        print(f"  ({u}, {v}) - weight: {weight}")
    print(f"Total weight: {total2}")
    print(f"✓ PASS" if len(mst2) == n2 - 1 else "✗ FAIL")
