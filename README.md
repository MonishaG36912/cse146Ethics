# CSE 102: Algorithm Showcase Project

A comprehensive exploration of advanced algorithmic techniques with deep implementations, rigorous complexity analysis, and practical applications.

## Project Overview

This project demonstrates mastery of **three fundamental algorithmic paradigms** that form the core of algorithmic design:

1. **Dynamic Programming** - Optimal substructure and memoization
2. **Graph Algorithms** - Network problems and structural analysis
3. **Greedy Algorithms** - Local optimization strategies

## Project Structure

```
cse102TAproject/
├── dynamic_programming/          # DP implementations and theory
├── graph_algorithms/             # Graph-based problem solutions
├── greedy_algorithms/            # Greedy strategy implementations
├── analysis/                     # Complexity analysis and comparisons
├── tests/                        # Comprehensive test suite
└── README.md
```

## Key Topics Covered

### Dynamic Programming
- **Longest Common Subsequence (LCS)** - String comparison problems
- **0/1 Knapsack** - Optimization with constraints
- **Matrix Chain Multiplication** - Optimal evaluation order
- **Coin Change** - Discrete optimization
- **Edit Distance** - String transformation metrics

**Complexity Insights**: Space optimization techniques, bottom-up vs top-down approaches, memoization patterns

### Graph Algorithms
- **Minimum Spanning Trees** - Kruskal's & Prim's algorithms
- **Single-Source Shortest Paths** - Dijkstra & Bellman-Ford
- **All-Pairs Shortest Paths** - Floyd-Warshall algorithm
- **Maximum Flow** - Ford-Fulkerson & networking

**Complexity Insights**: Graph representations, priority queue usage, relaxation techniques, flow conservation

### Greedy Algorithms
- **Huffman Coding** - Optimal prefix codes
- **Activity Selection** - Interval scheduling
- **Fractional Knapsack** - Greedy approximation
- **Topological Sort & Task Scheduling** - DAG ordering

**Complexity Insights**: Greedy choice property, exchange arguments, approximation guarantees

## How to Use

### Run Tests
```bash
python -m pytest tests/ -v
```

### View Analysis
```bash
python analysis/complexity_analysis.py
```

### Run Individual Implementations
```bash
python dynamic_programming/lcs.py
python graph_algorithms/mst.py
python greedy_algorithms/huffman.py
```

## Analysis & Complexity

Each implementation includes:
- **Time Complexity** - Detailed derivation
- **Space Complexity** - Memory analysis
- **Recurrence Relations** - Mathematical formulation
- **Trade-offs** - Design decisions explained
- **Examples** - Worked-through test cases

## Learning Outcomes

This project demonstrates:
✓ Deep understanding of algorithmic paradigms  
✓ Rigorous complexity analysis and proofs  
✓ Clean, production-quality code  
✓ Comprehensive testing and validation  
✓ Ability to explain trade-offs and design decisions  
✓ Connection between theory and practice  

---

*This project showcases advanced algorithmic thinking suitable for a course teaching assistant.*
