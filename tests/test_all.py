"""Comprehensive test suite for all algorithms."""

import sys
sys.path.insert(0, '..')

# Import all algorithms
from dynamic_programming.lcs import lcs_length, lcs_string, lcs_space_optimized
from dynamic_programming.knapsack import knapsack_01, knapsack_01_space_optimized
from dynamic_programming.edit_distance import edit_distance, edit_distance_space_optimized
from graph_algorithms.kruskal_mst import kruskal_mst
from graph_algorithms.dijkstra import dijkstra, dijkstra_matrix
from graph_algorithms.floyd_warshall import floyd_warshall, detect_negative_cycle
from greedy_algorithms.huffman import huffman_encode, huffman_decode, build_huffman_tree, build_huffman_codes
from greedy_algorithms.activity_selection import activity_selection, activity_selection_indexed
from greedy_algorithms.fractional_knapsack import fractional_knapsack


class TestRunner:
    """Run comprehensive tests on all algorithms."""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []
    
    def test(self, name, result, expected):
        """Record a test result."""
        status = "✓ PASS" if result == expected else "✗ FAIL"
        self.tests.append((name, status, result, expected))
        if result == expected:
            self.passed += 1
        else:
            self.failed += 1
    
    def print_results(self):
        """Print all test results."""
        print("\n" + "=" * 80)
        print("COMPREHENSIVE TEST SUITE RESULTS")
        print("=" * 80)
        
        current_category = None
        for name, status, result, expected in self.tests:
            category = name.split(":")[0]
            if category != current_category:
                print(f"\n{category}")
                current_category = category
            
            if status == "✓ PASS":
                print(f"  {status} {name}")
            else:
                print(f"  {status} {name}")
                print(f"       Expected: {expected}, Got: {result}")
        
        print("\n" + "=" * 80)
        print(f"TOTAL: {self.passed} passed, {self.failed} failed")
        print("=" * 80)


def run_all_tests():
    """Run comprehensive test suite."""
    runner = TestRunner()
    
    # ===== DYNAMIC PROGRAMMING TESTS =====
    print("Running Dynamic Programming tests...")
    
    # LCS tests
    runner.test("LCS: Basic", lcs_length("ABCDGH", "AEDFHR"), 3)
    runner.test("LCS: Empty", lcs_length("", "ABC"), 0)
    runner.test("LCS: Full match", lcs_length("ABC", "ABC"), 3)
    runner.test("LCS: No match", lcs_length("ABC", "DEF"), 0)
    
    # LCS string tests
    result = lcs_string("AGGTAB", "GXTXAYB")
    runner.test("LCS String: AGGTAB-GXTXAYB", len(result), 4)
    
    # LCS space optimized
    runner.test("LCS Space Opt: Basic", lcs_space_optimized("ABCDGH", "AEDFHR"), 3)
    
    # Knapsack tests
    runner.test("Knapsack: Classic", knapsack_01([10, 20, 30], [60, 100, 120], 50), 220)
    runner.test("Knapsack: Single item", knapsack_01([5], [100], 10), 100)
    runner.test("Knapsack: No capacity", knapsack_01([10, 20], [50, 100], 0), 0)
    runner.test("Knapsack Space Opt: Classic", knapsack_01_space_optimized([10, 20, 30], [60, 100, 120], 50), 220)
    
    # Edit distance tests
    runner.test("Edit Distance: kitten-sitting", edit_distance("kitten", "sitting"), 3)
    runner.test("Edit Distance: identical", edit_distance("abc", "abc"), 0)
    runner.test("Edit Distance: one empty", edit_distance("abc", ""), 3)
    runner.test("Edit Distance Space Opt", edit_distance_space_optimized("kitten", "sitting"), 3)
    
    # ===== GRAPH ALGORITHMS TESTS =====
    print("\nRunning Graph Algorithms tests...")
    
    # Kruskal's MST
    edges = [(1, 0, 1), (4, 0, 2), (2, 1, 2), (6, 1, 3), (3, 2, 3)]
    mst, total = kruskal_mst(4, edges)
    runner.test("Kruskal MST: Edge count", len(mst), 3)
    runner.test("Kruskal MST: Total weight", total, 6)
    
    # Dijkstra
    graph = {
        0: [(1, 4), (2, 2)],
        1: [(2, 1), (3, 5)],
        2: [(3, 8), (4, 10)],
        3: [(4, 2)],
        4: []
    }
    distances, _ = dijkstra(graph, 0)
    runner.test("Dijkstra: To vertex 4", distances[4], 12)
    runner.test("Dijkstra: To vertex 1", distances[1], 4)
    
    # Floyd-Warshall
    INF = float('inf')
    adj_matrix = [
        [0, 3, INF, 7],
        [8, 0, 2, INF],
        [5, INF, 0, 1],
        [2, INF, INF, 0]
    ]
    dist = floyd_warshall(adj_matrix)
    runner.test("Floyd-Warshall: 0->3", dist[0][3], 6)
    runner.test("Floyd-Warshall: No negative cycle", detect_negative_cycle(adj_matrix), False)
    
    # ===== GREEDY ALGORITHMS TESTS =====
    print("\nRunning Greedy Algorithms tests...")
    
    # Activity Selection
    activities = [(1, 3), (2, 5), (4, 6), (6, 7), (5, 8), (8, 9), (9, 10)]
    selected = activity_selection(activities)
    runner.test("Activity Selection: Count", len(selected), 4)
    
    # Huffman Coding
    text = "abacabad"
    encoded, codes = huffman_encode(text)
    root = build_huffman_tree({c: text.count(c) for c in set(text)})
    decoded = huffman_decode(encoded, root)
    runner.test("Huffman: Encode-Decode", decoded, text)
    runner.test("Huffman: Code count", len(codes), 3)  # 'a', 'b', 'd'
    
    # Fractional Knapsack
    items = [(60, 10), (100, 20), (120, 30)]
    total_value, _ = fractional_knapsack(items, 50)
    runner.test("Fractional Knapsack: Value", total_value, 240)
    
    # Print all results
    runner.print_results()
    
    return runner.failed == 0


if __name__ == "__main__":
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    all_passed = run_all_tests()
    sys.exit(0 if all_passed else 1)
