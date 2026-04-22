"""
Algorithm Decision Tree & Quick Reference

Use this to quickly determine which algorithm to use for a given problem.
"""

ALGORITHM_DECISION_TREE = """
ALGORITHM SELECTION DECISION TREE
==================================

START: "I have a problem to solve"
│
├─ "Is it related to finding a SUBSET or SEQUENCE?"
│  │
│  ├─ YES, and can I express in terms of subproblems?
│  │  │
│  │  └─ YES → Try DYNAMIC PROGRAMMING
│  │     │
│  │     ├─ Comparing sequences? → LCS
│  │     ├─ Resource allocation with constraint? → KNAPSACK
│  │     ├─ String transformation cost? → EDIT DISTANCE
│  │     ├─ Optimal ordering? → MATRIX CHAIN
│  │     └─ Coins/payment change? → COIN CHANGE
│  │
│  └─ NO, or greedy choice possible?
│     │
│     └─ YES, can prove greedy works? → Try GREEDY ALGORITHM
│        │
│        ├─ Non-overlapping intervals? → ACTIVITY SELECTION
│        ├─ Maximize value by ratio? → FRACTIONAL KNAPSACK
│        ├─ Binary encoding optimal? → HUFFMAN CODING
│        └─ Always safe choice? → GREEDY PROOF (exchange argument)
│
├─ "Is it related to NETWORKS or CONNECTIVITY?"
│  │
│  └─ YES → GRAPH ALGORITHM
│     │
│     ├─ Connect all vertices, minimize cost?
│     │  │
│     │  ├─ Sparse graph? → KRUSKAL'S (O(E log E))
│     │  └─ Dense graph? → PRIM'S (O(V² or E log V))
│     │
│     ├─ Find shortest paths?
│     │  │
│     │  ├─ Single source, non-negative? → DIJKSTRA
│     │  ├─ All pairs, possibly negative? → FLOYD-WARSHALL
│     │  ├─ Single source, possibly negative? → BELLMAN-FORD
│     │  └─ DAG (Directed Acyclic)? → DAG shortest paths
│     │
│     └─ Need traversal order?
│        │
│        ├─ Explore all neighbors first? → BFS
│        └─ Explore deep then backtrack? → DFS
│
└─ "Something else?"
   │
   └─ Probably needs SORTING or SEARCHING
      │
      ├─ Sort numbers? → QUICK SORT or MERGE SORT
      ├─ Count/Radix sort? → COUNT SORT or RADIX SORT
      └─ Search in sequence? → BINARY SEARCH or LINEAR SEARCH


QUICK REFERENCE LOOKUP TABLE
=============================

Problem: "Find longest matching subsequence"
Answer: LCS with Dynamic Programming
Time: O(m*n), Space: O(m*n) or O(min(m,n))

Problem: "Pack items to maximize value with weight limit"
Answer: DP (0/1 Knapsack) if can't take fractions, Greedy if can
DP Time: O(n*W), Greedy Time: O(n log n)

Problem: "Transform string to another with minimum edits"
Answer: Edit Distance with Dynamic Programming
Time: O(m*n), Space: O(m*n) or O(min(m,n))

Problem: "Connect all cities with minimum road cost"
Answer: Minimum Spanning Tree (Kruskal's or Prim's)
Time: O(E log E) or O(E log V), Space: O(V+E)

Problem: "Find shortest path from one city to all others"
Answer: Dijkstra's Algorithm (if non-negative weights)
Time: O((V+E) log V), Space: O(V)

Problem: "Find shortest paths between all pairs of cities"
Answer: Floyd-Warshall if need all pairs, Dijkstra V times otherwise
Time: O(V³) or O(V(V+E) log V), Space: O(V²)

Problem: "Encode text with minimum bits"
Answer: Huffman Coding with Greedy Algorithm
Time: O(n log n), Space: O(n)

Problem: "Select maximum non-overlapping activities"
Answer: Activity Selection with Greedy Algorithm
Time: O(n log n), Space: O(1)

Problem: "Maximize value with weight capacity, can take fractions"
Answer: Fractional Knapsack with Greedy Algorithm
Time: O(n log n), Space: O(n)


COMPLEXITY COMPARISON BY PROBLEM SIZE
======================================

n = 100 (small)
- O(n³) = 1 million ops ✓ fast
- O(n²) = 10K ops ✓ very fast
- O(n log n) = 664 ops ✓ instant

n = 1,000 (medium)
- O(n³) = 1 billion ops ✗ TOO SLOW
- O(n²) = 1 million ops ✓ slow but ok
- O(n log n) = 10K ops ✓ fast

n = 10,000 (large)
- O(n³) = 1 trillion ops ✗ WAY TOO SLOW
- O(n²) = 100 million ops ✗ TOO SLOW
- O(n log n) = 132K ops ✓ ok

n = 100,000 (huge)
- O(n log n) = 1.7M ops ✓ ok
- O(n) = 100K ops ✓ fast

IMPLICATION: Choose right algorithm!
- Floyd-W O(V³) only ok for small V (~500)
- DP O(n²) or O(nW) ok for n ~1000 or W ~1000
- Greedy O(n log n) ok for n up to millions


WHEN GREEDY WORKS vs DOESN'T
=============================

WORKS - Exchange Argument Valid:
✓ Activity Selection - prove earliest finish is always safe
✓ Huffman Coding - prove merging lowest frequency is optimal
✓ Fractional Knapsack - prove highest ratio is always safe
✓ Kruskal's MST - prove minimum edge won't hurt (union-find check)

DOESN'T WORK - Counterexample Exists:
✗ 0/1 Knapsack - counterexample with heavy high-value item
✗ Activity Selection (WEIGHTED) - counterexample with weights
✗ Coin Change (some coin systems) - counterexample exists
✗ General set cover - NP-hard, no greedy algorithm

KEY INSIGHT: When in doubt, try greedy first (easy to implement).
If counterexample found, use DP or exponential search instead.


DYNAMIC PROGRAMMING RECURRENCE PATTERNS
========================================

Pattern 1: String/Sequence Comparison
dp[i][j] = "answer for prefix 1..i and prefix 2..j"
Recurrence: Consider if elements match, else try both choices
Examples: LCS, Edit Distance

Pattern 2: Unbounded Choice
dp[i] = "answer for amount i (or first i items)"
Recurrence: Try each choice, take best
Examples: Coin Change, Fractional Knapsack, Unbounded Knapsack

Pattern 3: Bounded Choice
dp[i][w] = "answer for items 0..i-1 with weight limit w"
Recurrence: Include item i or don't, take best
Examples: 0/1 Knapsack

Pattern 4: Ordering/Arrangement
dp[i][j] = "answer for range i..j"
Recurrence: Try each split point k
Examples: Matrix Chain Multiplication, Burst Balloons

Pattern 5: Path/Graph Problems
dp[i][j] = "answer for cells/nodes i,j"
Recurrence: Come from each neighbor, take best
Examples: Shortest path DP, Grid paths


GREEDY ALGORITHM VERIFICATION CHECKLIST
========================================

For any potential greedy algorithm, verify:

□ Greedy Choice Property
  "Is the locally optimal choice always part of some globally optimal solution?"
  Proof: Exchange argument - show any non-greedy solution can be improved

□ Optimal Substructure
  "After making greedy choice, is remaining problem also optimal?"
  Proof: By definition of greedy choice property

□ No Counterexample
  "Can I find input where greedy fails?"
  If YES → greedy doesn't work
  If NO → greedy probably works

□ Implementation Correct
  "Does my code correctly implement the greedy strategy?"
  Test with examples and edge cases


BIG-O REFERENCE GUIDE
====================

O(1) - Constant
  Example: Access array[i], dict[key], stack push/pop

O(log n) - Logarithmic
  Example: Binary search, balanced tree operations

O(n) - Linear
  Example: Linear scan, linear search

O(n log n) - Linearithmic (common for sorting)
  Example: Merge sort, Heap sort, Quick sort (average)

O(n²) - Quadratic
  Example: Nested loops over same input, Bubble sort

O(n³) - Cubic
  Example: Triple nested loops, Floyd-Warshall

O(2ⁿ) - Exponential
  Example: Brute force subsets, recursive without memoization

O(n!) - Factorial
  Example: Brute force permutations


ALGORITHM PARADIGMS
===================

DYNAMIC PROGRAMMING (Build from subproblems)
- Use when: Optimal substructure + overlapping subproblems
- Approach: Top-down (memoization) or bottom-up (tabulation)
- Time tradeoff: Trade space for time

GREEDY (Local optimization)
- Use when: Greedy choice property + optimal substructure
- Approach: Make locally optimal choice repeatedly
- Risk: Doesn't work for all problems - must verify!

DIVIDE & CONQUER (Split into independent subproblems)
- Use when: Can split into independent, similar subproblems
- Approach: Divide, solve recursively, combine results
- Examples: Merge Sort, Quick Sort, Binary Search

GRAPH ALGORITHMS (Explore connectivity/structure)
- Use when: Can model problem as graph
- Approach: Traverse, find paths, find spanning trees
- Examples: BFS, DFS, Dijkstra, MST

SEARCHING & SORTING
- Searching: Linear search, binary search
- Sorting: O(n log n) comparison sorts, O(n) for special cases
"""

if __name__ == "__main__":
    print(ALGORITHM_DECISION_TREE)
    
    print("\n" + "=" * 80)
    print("USE THIS GUIDE TO:")
    print("1. Identify problem type")
    print("2. Choose appropriate algorithm")
    print("3. Estimate complexity")
    print("4. Verify approach before coding")
    print("=" * 80)
