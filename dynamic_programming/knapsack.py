"""
0/1 Knapsack Problem - Dynamic Programming Solution

PROBLEM: Given weights and values of n items, select items to maximize value
while keeping total weight ≤ W capacity. Each item can be taken at most once.

EXAMPLES:
- Items: [(value=60, weight=10), (value=100, weight=20), (value=120, weight=30)]
  Capacity: 50
  Optimal: Items 1,2 with value 220, weight 50

COMPLEXITY ANALYSIS:
- Time: O(n*W) where n is number of items and W is capacity
- Space: O(n*W) for DP table, optimizable to O(W)
- This is a pseudo-polynomial algorithm (depends on W value)
"""

def knapsack_01(weights: list, values: list, capacity: int) -> int:
    """
    Solve 0/1 Knapsack using bottom-up DP.
    
    Recurrence Relation:
    dp[i][w] = maximum value using items 0...i-1 with weight limit w
    
    For each item i and weight w:
    dp[i][w] = max(
        dp[i-1][w],              # Don't take item i
        dp[i-1][w-weights[i]] + values[i]  # Take item i (if w >= weights[i])
    )
    
    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity
    
    Returns:
        Maximum value achievable
    """
    n = len(weights)
    
    # dp[i][w] = max value using items 0..i-1 with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # Option 1: Don't take item i-1
            dp[i][w] = dp[i - 1][w]
            
            # Option 2: Take item i-1 (if it fits)
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i][w],
                    dp[i - 1][w - weights[i - 1]] + values[i - 1]
                )
    
    return dp[n][capacity]


def knapsack_01_with_items(weights: list, values: list, capacity: int) -> tuple:
    """
    Solve 0/1 Knapsack and return both the max value and selected items.
    
    Backtracking allows us to determine which items were selected.
    
    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity
    
    Returns:
        Tuple of (max_value, selected_items_indices)
    """
    n = len(weights)
    
    # Build DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - weights[i - 1]] + values[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    
    # Backtrack to find selected items
    selected = []
    i, w = n, capacity
    
    while i > 0 and w > 0:
        # If value came from taking item i-1
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i - 1)
            w -= weights[i - 1]
        i -= 1
    
    selected.reverse()
    return dp[n][capacity], selected


def knapsack_01_space_optimized(weights: list, values: list, capacity: int) -> int:
    """
    Space-optimized 0/1 Knapsack using 1D array.
    
    Key insight: We only need the previous row's values, so we can use
    a 1D array and update it in reverse order (to avoid using updated values).
    
    Complexity:
    - Time: O(n*W)
    - Space: O(W) - significant improvement from O(n*W)
    
    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity
    
    Returns:
        Maximum value achievable
    """
    n = len(weights)
    
    # dp[w] = max value with capacity w
    dp = [0] * (capacity + 1)
    
    # Process each item
    for i in range(n):
        # Traverse weights in reverse to avoid using updated values
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]


if __name__ == "__main__":
    # Test cases
    print("0/1 Knapsack Implementation Tests\n" + "=" * 50)
    
    # Test case 1
    weights = [10, 20, 30]
    values = [60, 100, 120]
    capacity = 50
    expected = 220
    
    result = knapsack_01(weights, values, capacity)
    result_opt = knapsack_01_space_optimized(weights, values, capacity)
    result_with_items, items = knapsack_01_with_items(weights, values, capacity)
    
    print(f"\nTest 1: Classic Example")
    print(f"Weights: {weights}")
    print(f"Values: {values}")
    print(f"Capacity: {capacity}")
    print(f"Expected: {expected}")
    print(f"Result (DP): {result}")
    print(f"Result (Space-optimized): {result_opt}")
    print(f"Result (With items): {result_with_items}")
    print(f"Selected items (indices): {items}")
    print(f"✓ PASS" if result == expected == result_opt == result_with_items else "✗ FAIL")
    
    # Test case 2: All items fit
    weights2 = [5, 10]
    values2 = [50, 100]
    capacity2 = 20
    expected2 = 150
    
    result2 = knapsack_01(weights2, values2, capacity2)
    print(f"\nTest 2: All items fit")
    print(f"Result: {result2}, Expected: {expected2}")
    print(f"✓ PASS" if result2 == expected2 else "✗ FAIL")
    
    # Test case 3: Single item
    weights3 = [5]
    values3 = [100]
    capacity3 = 10
    expected3 = 100
    
    result3 = knapsack_01(weights3, values3, capacity3)
    print(f"\nTest 3: Single item")
    print(f"Result: {result3}, Expected: {expected3}")
    print(f"✓ PASS" if result3 == expected3 else "✗ FAIL")
