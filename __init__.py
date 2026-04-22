"""
CSE 102 Algorithm Showcase Project

A comprehensive exploration of algorithmic paradigms with deep implementations,
rigorous complexity analysis, and practical applications.

Project Structure:
- dynamic_programming/: LCS, Knapsack, Edit Distance
- graph_algorithms/: Kruskal MST, Dijkstra, Floyd-Warshall
- greedy_algorithms/: Huffman, Activity Selection, Fractional Knapsack
- analysis/: Complexity analysis and comparison
- tests/: Comprehensive test suite

Documentation:
- README.md: Project overview and usage
- STUDY_GUIDE.py: Comprehensive learning guide
- INTERVIEW_GUIDE.py: TA interview preparation
- ALGORITHM_REFERENCE.py: Quick reference and decision trees
- requirements.txt: Setup instructions

Start here:
1. Read README.md for overview
2. Run tests: python tests/test_all.py
3. Study algorithms in their respective directories
4. Review STUDY_GUIDE.py for detailed explanations
5. Run analysis: python analysis/complexity_analysis.py

Created to demonstrate algorithmic mastery for CSE 102 TA position.
"""

__version__ = "1.0.0"
__author__ = "CSE 102 Candidate"

# Make submodules easily importable
from . import dynamic_programming
from . import graph_algorithms
from . import greedy_algorithms
from . import analysis
from . import tests
