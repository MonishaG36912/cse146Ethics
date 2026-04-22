"""
Edit Distance (Levenshtein Distance) - Dynamic Programming Solution

PROBLEM: Find the minimum number of single-character edits (insertions, 
deletions, substitutions) needed to transform one string into another.

EXAMPLES:
- "kitten" -> "sitting" requires 3 edits (substitute k->s, substitute e->i, insert g)
- "saturday" -> "sunday" requires 3 edits

APPLICATIONS:
- Spell correction
- DNA sequence alignment
- Similarity matching
- Approximate string matching

COMPLEXITY ANALYSIS:
- Time: O(m*n) where m and n are string lengths
- Space: O(m*n) for DP table, optimizable to O(min(m,n))
"""

def edit_distance(s1: str, s2: str) -> int:
    """
    Calculate minimum edit distance between two strings.
    
    Recurrence Relation:
    dp[i][j] = edit distance between s1[0:i] and s2[0:j]
    
    Base cases:
    - dp[0][j] = j (need j insertions)
    - dp[i][0] = i (need i deletions)
    
    Recurrence:
    If s1[i-1] == s2[j-1]:
        dp[i][j] = dp[i-1][j-1]  # No operation needed
    Else:
        dp[i][j] = 1 + min(
            dp[i-1][j],      # Delete from s1
            dp[i][j-1],      # Insert into s1
            dp[i-1][j-1]     # Substitute
        )
    
    Args:
        s1: First string
        s2: Second string
    
    Returns:
        Minimum number of edits needed
    """
    m, n = len(s1), len(s2)
    
    # dp[i][j] = edit distance between s1[0:i] and s2[0:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Base cases: converting empty string to/from another string
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                # Characters match, no operation needed
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # Take minimum of three operations
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Delete s1[i-1]
                    dp[i][j - 1],      # Insert s2[j-1]
                    dp[i - 1][j - 1]   # Replace s1[i-1] with s2[j-1]
                )
    
    return dp[m][n]


def edit_distance_with_operations(s1: str, s2: str) -> tuple:
    """
    Calculate edit distance and return the sequence of operations.
    
    Args:
        s1: First string
        s2: Second string
    
    Returns:
        Tuple of (distance, list_of_operations)
        Each operation is a tuple (operation_type, position, char)
    """
    m, n = len(s1), len(s2)
    
    # Build DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],
                    dp[i][j - 1],
                    dp[i - 1][j - 1]
                )
    
    # Backtrack to find operations
    operations = []
    i, j = m, n
    
    while i > 0 or j > 0:
        if i > 0 and j > 0 and s1[i - 1] == s2[j - 1]:
            # Characters match
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and dp[i][j] == 1 + dp[i - 1][j - 1]:
            # Substitution
            operations.append(("replace", i - 1, s1[i - 1], s2[j - 1]))
            i -= 1
            j -= 1
        elif j > 0 and dp[i][j] == 1 + dp[i][j - 1]:
            # Insertion
            operations.append(("insert", i, s2[j - 1]))
            j -= 1
        else:
            # Deletion
            operations.append(("delete", i - 1, s1[i - 1]))
            i -= 1
    
    operations.reverse()
    return dp[m][n], operations


def edit_distance_space_optimized(s1: str, s2: str) -> int:
    """
    Space-optimized edit distance using rolling arrays.
    
    Complexity:
    - Time: O(m*n)
    - Space: O(min(m,n))
    
    Args:
        s1: First string
        s2: Second string
    
    Returns:
        Minimum edit distance
    """
    if len(s1) < len(s2):
        s1, s2 = s2, s1
    
    m, n = len(s1), len(s2)
    
    prev = list(range(n + 1))
    curr = [0] * (n + 1)
    
    for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        
        prev, curr = curr, prev
    
    return prev[n]


if __name__ == "__main__":
    print("Edit Distance Implementation Tests\n" + "=" * 50)
    
    test_cases = [
        ("kitten", "sitting", 3),
        ("saturday", "sunday", 3),
        ("", "abc", 3),
        ("abc", "", 3),
        ("abc", "abc", 0),
        ("abc", "def", 3),
    ]
    
    for s1, s2, expected in test_cases:
        distance = edit_distance(s1, s2)
        distance_opt = edit_distance_space_optimized(s1, s2)
        distance_with_ops, operations = edit_distance_with_operations(s1, s2)
        
        print(f"\nTransform '{s1}' -> '{s2}'")
        print(f"Expected distance: {expected}")
        print(f"Calculated distance: {distance}")
        print(f"Space-optimized: {distance_opt}")
        print(f"Distance with operations: {distance_with_ops}")
        print(f"Operations: {operations[:3]}")  # Show first 3 operations
        print(f"✓ PASS" if distance == expected == distance_opt == distance_with_ops else "✗ FAIL")
