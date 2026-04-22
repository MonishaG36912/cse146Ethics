"""
COMPREHENSIVE ALGORITHM STUDY GUIDE & PROJECT DOCUMENTATION

This document explains the structure, learning objectives, and implementation
details of the CSE 102 TA Showcase Project.
"""

# ============================================================================
# PROJECT OVERVIEW
# ============================================================================

"""
This project demonstrates mastery of three core algorithmic paradigms:

1. DYNAMIC PROGRAMMING - Building optimal solutions from subproblems
2. GRAPH ALGORITHMS - Solving network and connectivity problems  
3. GREEDY ALGORITHMS - Local optimization for global optimality

Each section includes:
- Clean, documented implementations
- Rigorous complexity analysis
- Multiple solution approaches (time vs space tradeoffs)
- Test cases with edge cases
- Real-world applications

LEARNING OBJECTIVES:
✓ Understand when and why to use each paradigm
✓ Analyze time and space complexity rigorously
✓ Implement efficient solutions
✓ Recognize problem structure
✓ Compare alternative approaches
✓ Verify correctness with test cases
"""

# ============================================================================
# DYNAMIC PROGRAMMING SECTION
# ============================================================================

"""
DYNAMIC PROGRAMMING OVERVIEW
============================

Core Principle: Build optimal solutions from solutions to subproblems
Store solutions to avoid recomputation (memoization/bottom-up)

Two Key Properties:
1. Optimal Substructure: Problem's solution = optimal solutions to subproblems
2. Overlapping Subproblems: Same subproblems solved multiple times

IMPLEMENTATIONS:

1. LONGEST COMMON SUBSEQUENCE (LCS)
   Problem: Find longest subsequence common to two strings
   Recurrence: LCS[i][j] = LCS[i-1][j-1]+1 if match, else max(LCS[i-1][j], LCS[i][j-1])
   Time: O(m*n), Space: O(m*n), Space-optimized: O(min(m,n))
   Uses: Diff algorithms, DNA comparison, version control
   
   Key Insights:
   - Characters either match (use both) or don't (try excluding each)
   - Space optimization: only need previous row (rolling array)
   - Can reconstruct actual LCS by backtracking through table

2. 0/1 KNAPSACK
   Problem: Maximize value with weight constraint, each item at most once
   Recurrence: dp[i][w] = max(dp[i-1][w], dp[i-1][w-weight[i]] + value[i])
   Time: O(n*W) [pseudo-polynomial], Space: O(n*W), optimizable to O(W)
   Uses: Resource allocation, budget optimization, container loading
   
   Key Insights:
   - Greedy fails: can't just take by value or by value/weight ratio
   - Must consider all combinations up to capacity
   - Space optimization: process weights in reverse order with 1D array

3. EDIT DISTANCE (LEVENSHTEIN)
   Problem: Minimum edits (insert, delete, replace) to transform string A to B
   Recurrence: dp[i][j] = 0 if match, 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
   Time: O(m*n), Space: O(m*n), optimizable to O(min(m,n))
   Uses: Spell correction, DNA alignment, plagiarism detection
   
   Key Insights:
   - Three operations: delete (move up), insert (move left), replace (move diagonal)
   - Can reconstruct sequence of actual edits via backtracking
   - Forms basis of approximate string matching algorithms

WHEN TO USE DYNAMIC PROGRAMMING:
- Can define problem in terms of subproblems
- Subproblems overlap (computed multiple times recursively)
- Optimal solution uses optimal solutions to subproblems
- Want to avoid exponential recursion

COMPARISON: Recursive vs Iterative DP
- Recursive (top-down): natural problem structure, memoization automatic
- Iterative (bottom-up): avoid function call overhead, easy space optimization
"""

# ============================================================================
# GRAPH ALGORITHMS SECTION
# ============================================================================

"""
GRAPH ALGORITHMS OVERVIEW
==========================

Two Major Problem Classes:
1. Minimum Spanning Tree: Connect all vertices with minimum total weight
2. Shortest Paths: Find minimum distance paths between vertices

IMPLEMENTATIONS:

1. KRUSKAL'S MINIMUM SPANNING TREE (Greedy Algorithm)
   Problem: Find subset of edges connecting all vertices with minimum weight
   Algorithm: Sort edges, greedily add if doesn't create cycle (union-find)
   Time: O(E log E), Space: O(V + E)
   Greedy Property: Always safe to add minimum weight edge that doesn't cycle
   
   Key Insights:
   - Uses union-find for O(α(n)) cycle detection
   - Works on disconnected graphs (returns forest)
   - Stable: order of equal-weight edges doesn't matter
   - Space vs Density: better than Prim's for sparse graphs

2. DIJKSTRA'S SINGLE-SOURCE SHORTEST PATHS (Greedy Algorithm)
   Problem: Find shortest paths from source to all vertices
   Algorithm: Min-heap priority queue, relax edges in order of distance
   Time: O((V + E) log V) with binary heap, Space: O(V)
   Greedy Property: Always process closest unvisited vertex next
   
   Key Insights:
   - ONLY works with non-negative edge weights!
   - Invariant: distance[v] is optimal when v is extracted
   - Why greedy works: If dist[v] suboptimal, would find shorter path first
   - Alternative: run Bellman-Ford O(V*E) for negative weights
   - Alternative: Reweight edges and use Dijkstra

3. FLOYD-WARSHALL ALL-PAIRS SHORTEST PATHS (Dynamic Programming)
   Problem: Shortest paths between all pairs of vertices
   Algorithm: For each intermediate vertex k, relax all pairs through k
   Time: O(V³), Space: O(V²)
   DP Property: Gradually include more allowed intermediate vertices
   
   Key Insights:
   - Works with negative weights (detects negative cycles!)
   - DP formulation: dist[i][j] using intermediate vertices from {0..k}
   - Simpler than running Dijkstra V times
   - For sparse graphs + non-negative: better to run Dijkstra V times
   - Space optimization possible (iterative refinement in-place)

COMPARISON TABLE: Shortest Path Algorithms
┌──────────────────┬──────────────┬──────────────┬──────────────┐
│ Algorithm        │ Time         │ Negative OK  │ All Pairs    │
├──────────────────┼──────────────┼──────────────┼──────────────┤
│ Dijkstra         │ O((V+E)logV) │ No           │ No           │
│ Bellman-Ford     │ O(V*E)       │ Yes          │ No           │
│ Floyd-Warshall   │ O(V³)        │ Yes          │ Yes          │
│ Dijkstra V times │ O(V(V+E)logV)│ No           │ Yes          │
└──────────────────┴──────────────┴──────────────┴──────────────┘

GRAPH REPRESENTATION:
- Adjacency List: O(V + E) space, better for sparse graphs
- Adjacency Matrix: O(V²) space, better for dense graphs, easier for Floyd-W
"""

# ============================================================================
# GREEDY ALGORITHMS SECTION
# ============================================================================

"""
GREEDY ALGORITHMS OVERVIEW
===========================

Core Principle: Make locally optimal choice at each step
Hope: Local optimality leads to global optimality

WARNING: Greedy doesn't work for all problems! Must verify:
1. Greedy Choice Property: local optimal is part of global optimal
2. Optimal Substructure: remaining problem is independent

IMPLEMENTATIONS:

1. HUFFMAN CODING (Greedy Algorithm)
   Problem: Create optimal prefix binary codes for characters
   Algorithm: Build tree by repeatedly merging two lowest-frequency nodes
   Time: O(n log n) where n = unique characters, Space: O(n)
   Optimality: Provably optimal for prefix codes
   
   Key Insights:
   - Exchange argument: any other tree has ≥ same average code length
   - Frequent characters get shorter codes
   - Creates prefix-free codes (can uniquely decode)
   - Applications: Data compression (basis of gzip, JPEG)

2. ACTIVITY SELECTION (Greedy Algorithm)
   Problem: Select maximum number of non-overlapping activities
   Algorithm: Sort by finish time, greedily select earliest finishing
   Time: O(n log n), Space: O(1)
   Greedy Choice: Always picking earliest finishing is optimal
   
   Key Insights:
   - Greedy choice property: if don't pick earliest finish, can do better
   - Optimal substructure: after picking one, subproblem is independent
   - Proof: exchange argument - swap any activity with earliest finisher
   - WEIGHTED variant needs DP (greedy fails!)

3. FRACTIONAL KNAPSACK (Greedy Algorithm)
   Problem: Maximize value with weight constraint, CAN take partial items
   Algorithm: Sort by value/weight ratio, greedily select items
   Time: O(n log n), Space: O(n)
   Optimality: Greedy is optimal for fractional case
   
   Key Insights:
   - Key difference from 0/1 Knapsack: can take fractions
   - Greedy by ratio IS optimal (exchange argument works)
   - 0/1 Knapsack: same greedy fails (needs DP)
   - Why exchange argument works: can always improve non-greedy solution

WHEN TO USE GREEDY:
- Problem exhibits greedy choice property
- Can verify correctness with exchange argument
- Want simple O(n) or O(n log n) solution
- Alternative: use if DP/exact solution too slow (approximation)

VERIFYING GREEDY CORRECTNESS:
1. Prove greedy choice is always safe
2. Prove subproblem is independent
3. Use exchange argument: prove any different solution improvable
4. Example counterexample if false
"""

# ============================================================================
# PROBLEM-SOLVING STRATEGY
# ============================================================================

"""
RECOGNIZING PROBLEM TYPE
=========================

IS THIS DYNAMIC PROGRAMMING?
1. Can problem be decomposed into subproblems?
2. Are subproblems overlapping?
3. Is there optimal substructure?
4. Can I write a recurrence relation?
→ Answer YES to all? Try DP

IS THIS GREEDY?
1. Can I make a local choice?
2. Does greedy choice lead to optimal solution?
3. Can I prove correctness with exchange argument?
4. Is there obvious ordering/priority?
→ Answer YES? Try greedy first (simpler)

IS THIS GRAPH?
1. Can problem be modeled as graph?
2. Need spanning tree? → MST algorithms
3. Need shortest path? → Dijkstra/Bellman-Ford/Floyd-Warshall
4. Need connectivity? → Union-find
5. Need traversal? → DFS/BFS
→ Use appropriate graph algorithm

COMPLEXITY ANALYSIS PROCESS:
1. Count loops: nested loops → multiply counts
2. Identify data structures: array, heap, hash table, tree
3. Operation costs: array access O(1), heap operations O(log n)
4. Add up: total = sum of operation costs
5. Simplify: drop constants, keep dominant term
6. Verify: sanity check against known similar algorithms
"""

# ============================================================================
# CODE QUALITY & BEST PRACTICES
# ============================================================================

"""
IMPLEMENTATION PRINCIPLES
==========================

1. CLARITY OVER CLEVERNESS
   - Clear variable names
   - Obvious algorithm structure
   - Comments for non-obvious parts

2. CORRECTNESS FIRST
   - Handle edge cases (empty input, single element, etc.)
   - Test thoroughly before optimization
   - Verify with examples from problem statement

3. COMPLEXITY AWARENESS
   - Understand exact complexity (not just big-O)
   - Know constants (quick sort often slower than merge sort for small n)
   - Consider practical limits (what if n = 10⁶?)

4. SPACE-TIME TRADEOFFS
   - Memoization: trade space for time (avoid recomputation)
   - Precomputation: build data structures for repeated queries
   - In-place: reduce space at cost of destructiveness

5. TESTING STRATEGY
   - Unit tests: each function independently
   - Integration tests: full algorithm end-to-end
   - Edge cases: empty, single, maximum size inputs
   - Stress tests: verify complexity with timing

6. DOCUMENTATION
   - Explain the algorithm approach
   - State preconditions and postconditions
   - Justify complexity analysis
   - Show examples with actual execution
"""

# ============================================================================
# INTERVIEW PREPARATION
# ============================================================================

"""
DEMONSTRATING MASTERY
======================

WHEN SOLVING A PROBLEM:

1. UNDERSTAND (1-2 min)
   - Ask clarifying questions
   - Confirm input constraints
   - Work through small example

2. PLAN (2-3 min)
   - Identify problem type (DP, Greedy, Graph, etc.)
   - Sketch high-level approach
   - Estimate complexity before coding

3. IMPLEMENT (5-10 min)
   - Clear, readable code
   - Handle edge cases
   - Add comments for tricky parts

4. VERIFY (2-3 min)
   - Test with provided example
   - Test edge cases
   - Trace through with actual input

5. OPTIMIZE (if time)
   - Discuss space/time tradeoffs
   - Consider alternative approaches
   - Explain when each is appropriate

RED FLAGS TO AVOID:
- Jump to coding without planning
- Ignore edge cases
- Write unreadable code
- Wrong complexity analysis
- No verification

GREEN FLAGS TO DEMONSTRATE:
- Clear problem understanding
- Correct complexity analysis
- Clean, readable code
- Thorough testing
- Discussion of tradeoffs
- Knowledge of alternatives
"""

# ============================================================================
# FURTHER STUDY
# ============================================================================

"""
RELATED TOPICS NOT COVERED HERE (but in CSE 102 syllabus):

1. SORTING ALGORITHMS (should already know well)
   - Comparison: O(n log n) lower bound
   - Heap Sort, Quick Sort: comparison-based
   - Counting Sort, Radix Sort: non-comparison

2. DIVIDE & CONQUER
   - Master method for recurrence relations
   - Quick Sort, Merge Sort, etc.
   - Strassen's matrix multiplication

3. PROBABILISTIC ANALYSIS
   - Expected time analysis
   - Why Quick Sort is usually O(n log n)

4. AMORTIZED ANALYSIS
   - Dynamic arrays (amortized O(1) insertion)
   - Splay trees
   - How to distribute costs

5. MAXIMUM FLOW
   - Ford-Fulkerson algorithm
   - Applications: circulation, matching, etc.

6. ADVANCED TOPICS
   - NP-Completeness and approximation
   - Randomized algorithms
   - String matching algorithms (KMP, Boyer-Moore)

This project covers the fundamentals deeply.
The syllabus topics provide the complete algorithmic toolkit.
"""

if __name__ == "__main__":
    print(__doc__)
    print("\n" + "=" * 80)
    print("STUDY GUIDE COMPLETE")
    print("=" * 80)
    print("\nUse this as reference while studying the implementations.")
    print("Read the docstrings in each algorithm file for detailed explanations.")
    print("Run test_all.py to verify all implementations work correctly.")
    print("Run complexity_analysis.py to review complexity analysis details.")
