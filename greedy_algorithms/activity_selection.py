"""
Activity Selection Problem - Greedy Algorithm

PROBLEM: Select maximum number of activities that don't overlap in time.
Each activity has a start time and finish time. Two activities are compatible
if they don't overlap (finish time of one ≤ start time of other).

EXAMPLES:
- Activities: [(1,3), (2,5), (4,6), (6,7), (5,8), (8,9), (9,10)]
- Can select: (1,3), (4,6), (8,9) or (1,3), (6,7), (8,9) etc. - max 3-4 activities

KEY GREEDY INSIGHT: Always select the activity that finishes earliest!
This leaves maximum room for future activities.

ALGORITHM:
1. Sort activities by finish time
2. Select first activity
3. For each remaining activity:
   - If its start time ≥ previous activity's finish time, select it

COMPLEXITY ANALYSIS:
- Time: O(n log n) for sorting
- Space: O(1) if not counting output
- Optimal: Greedy solution is provably optimal

CORRECTNESS PROOF (Exchange Argument):
Let OPT = optimal solution, GREEDY = greedy solution
- Both select disjoint activities
- GREEDY[1] finishes before/same as OPT[1]
- By induction: GREEDY selects as many as OPT
"""

def activity_selection(activities: list) -> list:
    """
    Select maximum number of non-overlapping activities.
    
    Args:
        activities: List of (start_time, finish_time) tuples
    
    Returns:
        List of selected activities in order
    """
    if not activities:
        return []
    
    # Sort by finish time (greedy criterion)
    sorted_activities = sorted(activities, key=lambda x: x[1])
    
    # Select first activity
    selected = [sorted_activities[0]]
    last_finish = sorted_activities[0][1]
    
    # Greedily select compatible activities
    for start, finish in sorted_activities[1:]:
        if start >= last_finish:  # Compatible with previous
            selected.append((start, finish))
            last_finish = finish
    
    return selected


def activity_selection_indexed(activities: list) -> list:
    """
    Return indices of selected activities in original list.
    
    Args:
        activities: List of (start_time, finish_time) tuples
    
    Returns:
        List of indices of selected activities
    """
    if not activities:
        return []
    
    # Create indexed activities: (start, finish, original_index)
    indexed = [(start, finish, i) for i, (start, finish) in enumerate(activities)]
    
    # Sort by finish time
    sorted_indexed = sorted(indexed, key=lambda x: x[1])
    
    # Select greedily
    selected_indices = [sorted_indexed[0][2]]
    last_finish = sorted_indexed[0][1]
    
    for start, finish, idx in sorted_indexed[1:]:
        if start >= last_finish:
            selected_indices.append(idx)
            last_finish = finish
    
    return sorted(selected_indices)  # Return in original order


def activity_selection_weighted(activities: list) -> tuple:
    """
    Weighted activity selection using Dynamic Programming (for comparison).
    
    This shows the difference: unweighted greedy is optimal,
    but weighted version needs DP!
    
    Args:
        activities: List of (start_time, finish_time, weight) tuples
    
    Returns:
        Tuple of (max_weight, selected_activities)
    """
    if not activities:
        return 0, []
    
    # Sort by finish time
    sorted_activities = sorted(activities, key=lambda x: x[1])
    n = len(sorted_activities)
    
    # dp[i] = max weight using activities 0..i
    dp = [0] * n
    selected = [None] * n
    
    # Base case
    dp[0] = sorted_activities[0][2]
    selected[0] = [0]
    
    for i in range(1, n):
        start_i, finish_i, weight_i = sorted_activities[i]
        
        # Option 1: Don't include activity i
        option1_weight = dp[i - 1]
        option1_selected = selected[i - 1][:]
        
        # Option 2: Include activity i
        # Find latest compatible activity
        latest_compatible = -1
        for j in range(i - 1, -1, -1):
            if sorted_activities[j][1] <= start_i:
                latest_compatible = j
                break
        
        prev_weight = dp[latest_compatible] if latest_compatible >= 0 else 0
        option2_weight = prev_weight + weight_i
        option2_selected = (selected[latest_compatible][:] if latest_compatible >= 0 else []) + [i]
        
        # Choose better option
        if option2_weight > option1_weight:
            dp[i] = option2_weight
            selected[i] = option2_selected
        else:
            dp[i] = option1_weight
            selected[i] = option1_selected
    
    # Reconstruct activities from indices
    indices = selected[n - 1]
    result_activities = [sorted_activities[i][:2] for i in indices]
    
    return dp[n - 1], result_activities


if __name__ == "__main__":
    print("Activity Selection Tests\n" + "=" * 50)
    
    # Test case 1: Classic example
    activities = [
        (1, 3),
        (2, 5),
        (4, 6),
        (6, 7),
        (5, 8),
        (8, 9),
        (9, 10)
    ]
    
    print(f"\nTest 1: Classic activity selection")
    print(f"Activities (start, finish):")
    for i, (s, f) in enumerate(activities):
        print(f"  {i}: ({s}, {f})")
    
    selected = activity_selection(activities)
    print(f"\nMaximum activities that can be selected: {len(selected)}")
    print(f"Selected activities: {selected}")
    
    # Test case 2: With indices
    print(f"\nTest 2: Selection with original indices")
    indices = activity_selection_indexed(activities)
    print(f"Selected indices: {indices}")
    print(f"Selected activities: {[activities[i] for i in indices]}")
    
    # Test case 3: Weighted activities (for comparison)
    print(f"\nTest 3: Weighted activities (DP needed for optimality)")
    weighted_activities = [
        (1, 3, 10),   # (start, finish, weight)
        (2, 5, 15),
        (4, 6, 5),
        (6, 7, 5),
        (5, 8, 3),
        (8, 9, 10),
        (9, 10, 20)
    ]
    
    max_weight, selected_weighted = activity_selection_weighted(weighted_activities)
    print(f"Weighted activities (start, finish, weight):")
    for i, (s, f, w) in enumerate(weighted_activities):
        print(f"  {i}: ({s}, {f}, weight={w})")
    
    print(f"\nOptimal total weight: {max_weight}")
    print(f"Selected activities: {selected_weighted}")
    print(f"✓ PASS" if len(selected) > 0 else "✗ FAIL")
