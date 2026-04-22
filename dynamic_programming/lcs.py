"""
Longest Common Subsequence (LCS) - Dynamic Programming Solution

PROBLEM: Find the longest subsequence common to two sequences.
A subsequence is derived from another sequence by deleting some or no elements
without changing the order of the remaining elements.

EXAMPLES:
- LCS("ABCDGH", "AEDFHR") = "ADH" (length 3)
- LCS("AGGTAB", "GXTXAYB") = "GTAB" (length 4)

COMPLEXITY ANALYSIS:
- Time: O(m*n) where m and n are lengths of the two sequences
- Space: O(m*n) for DP table, can be optimized to O(min(m,n)) with space optimization
"""

def lcs_length(X: str, Y: str) -> int:
    """
    Compute the length of LCS using bottom-up DP.
    
    Recurrence Relation:
    LCS[i][j] = 
        - 0 if i == 0 or j == 0
        - LCS[i-1][j-1] + 1 if X[i-1] == Y[j-1]
        - max(LCS[i-1][j], LCS[i][j-1]) otherwise
    
    Args:
        X: First sequence
        Y: Second sequence
    
    Returns:
        Length of the longest common subsequence
    """
    m, n = len(X), len(Y)
    
    # DP table: dp[i][j] = length of LCS of X[0:i] and Y[0:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[m][n]


def lcs_string(X: str, Y: str) -> str:
    """
    Reconstruct the actual LCS string from DP table.
    
    By backtracking through the DP table, we can determine which characters
    were actually part of the LCS.
    
    Args:
        X: First sequence
        Y: Second sequence
    
    Returns:
        The longest common subsequence as a string
    """
    m, n = len(X), len(Y)
    
    # Build DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # Backtrack to find the actual LCS
    lcs = []
    i, j = m, n
    
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            # Characters match: they're part of LCS
            lcs.append(X[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            # Move up (X contributed more)
            i -= 1
        else:
            # Move left (Y contributed more)
            j -= 1
    
    # LCS was built in reverse order
    return ''.join(reversed(lcs))


def lcs_space_optimized(X: str, Y: str) -> int:
    """
    Space-optimized LCS using rolling array technique.
    
    Since we only need the previous row to compute the current row,
    we can use O(min(m,n)) space instead of O(m*n).
    
    Complexity:
    - Time: O(m*n) - same as before
    - Space: O(min(m,n)) - significant improvement
    
    Args:
        X: First sequence
        Y: Second sequence
    
    Returns:
        Length of LCS
    """
    if len(X) < len(Y):
        X, Y = Y, X  # Ensure X is shorter for space efficiency
    
    m, n = len(X), len(Y)
    prev = [0] * (m + 1)
    curr = [0] * (m + 1)
    
    for j in range(1, n + 1):
        for i in range(1, m + 1):
            if X[i - 1] == Y[j - 1]:
                curr[i] = prev[i - 1] + 1
            else:
                curr[i] = max(prev[i], curr[i - 1])
        
        prev, curr = curr, prev
    
    return prev[m]


if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("ABCDGH", "AEDFHR", 3),
        ("AGGTAB", "GXTXAYB", 4),
        ("ABC", "DEF", 0),
        ("AAA", "AAA", 3),
        ("", "ABC", 0),
    ]
    
    print("LCS Implementation Tests\n" + "=" * 50)
    
    for X, Y, expected in test_cases:
        length = lcs_length(X, Y)
        string = lcs_string(X, Y)
        length_opt = lcs_space_optimized(X, Y)
        
        print(f"\nX: '{X}', Y: '{Y}'")
        print(f"Expected length: {expected}")
        print(f"LCS length: {length}")
        print(f"LCS string: '{string}'")
        print(f"Space-optimized result: {length_opt}")
        print(f"✓ PASS" if length == expected == length_opt else "✗ FAIL")
