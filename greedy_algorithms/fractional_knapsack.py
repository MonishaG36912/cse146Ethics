"""
Fractional Knapsack - Greedy Algorithm

PROBLEM: Given items with weights and values, select items (or fractions of items)
to maximize value while staying within weight capacity. Unlike 0/1 knapsack,
we can take partial quantities of each item.

EXAMPLES:
- Items: [(value=60, weight=10), (value=100, weight=20), (value=120, weight=30)]
  Capacity: 50
  Greedy by value/weight ratio: Take full items with best ratios first

KEY GREEDY INSIGHT: Sort by value-to-weight ratio (value/weight) and 
greedily select items in this order until capacity is full.

ALGORITHM:
1. Calculate value/weight ratio for each item
2. Sort items by ratio in descending order
3. For each item in order:
   - Take as much as possible (full or partial)
   - Update remaining capacity
4. Stop when capacity is full

COMPLEXITY ANALYSIS:
- Time: O(n log n) for sorting
- Space: O(n) for storing ratios
- Optimal: Greedy solution is provably optimal for fractional knapsack

CORRECTNESS: 
- Greedy choice property: taking item with highest ratio is safe
- Optimal substructure: remaining capacity is sub-problem
- Exchange argument: any other solution can be improved
"""

def fractional_knapsack(items: list, capacity: float) -> tuple:
    """
    Solve fractional knapsack using greedy algorithm.
    
    Args:
        items: List of (value, weight) tuples
        capacity: Maximum weight capacity
    
    Returns:
        Tuple of (total_value, selected_items)
        where selected_items is list of (value, weight_taken, ratio)
    """
    if not items or capacity <= 0:
        return 0, []
    
    # Calculate value-to-weight ratio for each item
    # Format: (ratio, value, weight, original_index)
    items_with_ratio = []
    for i, (value, weight) in enumerate(items):
        ratio = value / weight if weight > 0 else 0
        items_with_ratio.append((ratio, value, weight, i))
    
    # Sort by ratio in descending order (greedy criterion)
    items_with_ratio.sort(reverse=True)
    
    total_value = 0
    selected = []
    remaining_capacity = capacity
    
    # Greedily select items
    for ratio, value, weight, idx in items_with_ratio:
        if remaining_capacity <= 0:
            break
        
        if weight <= remaining_capacity:
            # Take full item
            total_value += value
            selected.append((value, weight, ratio, idx))
            remaining_capacity -= weight
        else:
            # Take partial item (fraction)
            fraction = remaining_capacity / weight
            taken_value = fraction * value
            total_value += taken_value
            selected.append((taken_value, remaining_capacity, ratio, idx))
            remaining_capacity = 0
            break
    
    return total_value, selected


def fractional_knapsack_detailed(items: list, capacity: float) -> dict:
    """
    Solve fractional knapsack with detailed analysis.
    
    Args:
        items: List of (value, weight) tuples
        capacity: Maximum weight capacity
    
    Returns:
        Dictionary with solution details
    """
    if not items or capacity <= 0:
        return {
            "total_value": 0,
            "total_weight": 0,
            "items": [],
            "capacity_used_percent": 0
        }
    
    # Calculate ratios
    items_with_ratio = []
    for i, (value, weight) in enumerate(items):
        ratio = value / weight if weight > 0 else 0
        items_with_ratio.append({
            "index": i,
            "value": value,
            "weight": weight,
            "ratio": ratio,
            "fraction": 0,
            "taken_value": 0
        })
    
    # Sort by ratio
    items_with_ratio.sort(key=lambda x: x["ratio"], reverse=True)
    
    total_value = 0
    total_weight = 0
    remaining_capacity = capacity
    
    # Greedily select items
    for item in items_with_ratio:
        if remaining_capacity <= 0:
            break
        
        if item["weight"] <= remaining_capacity:
            # Take full item
            item["fraction"] = 1.0
            item["taken_value"] = item["value"]
            total_value += item["value"]
            total_weight += item["weight"]
            remaining_capacity -= item["weight"]
        else:
            # Take partial item
            item["fraction"] = remaining_capacity / item["weight"]
            item["taken_value"] = item["fraction"] * item["value"]
            total_value += item["taken_value"]
            total_weight += remaining_capacity
            remaining_capacity = 0
            break
    
    return {
        "total_value": total_value,
        "total_weight": total_weight,
        "capacity": capacity,
        "capacity_used_percent": (total_weight / capacity) * 100,
        "items": items_with_ratio
    }


if __name__ == "__main__":
    print("Fractional Knapsack Tests\n" + "=" * 50)
    
    # Test case 1: Classic example
    items = [
        (60, 10),    # (value, weight)
        (100, 20),
        (120, 30)
    ]
    capacity = 50
    
    print(f"\nTest 1: Classic fractional knapsack")
    print(f"Items (value, weight):")
    for i, (v, w) in enumerate(items):
        print(f"  Item {i}: value={v}, weight={w}, ratio={v/w:.2f}")
    print(f"Capacity: {capacity}")
    
    total_value, selected = fractional_knapsack(items, capacity)
    
    print(f"\nGreedy selection (by value/weight ratio):")
    total_weight = 0
    for taken_value, weight_taken, ratio, idx in selected:
        original_value, original_weight = items[idx]
        fraction = weight_taken / original_weight
        print(f"  Item {idx}: {fraction:.2%} of (value={original_value}, weight={original_weight})")
        print(f"           Taken value: {taken_value:.2f}, Weight: {weight_taken}")
        total_weight += weight_taken
    
    print(f"\nTotal value: {total_value:.2f}")
    print(f"Total weight: {total_weight:.2f}/{capacity}")
    
    # Test case 2: Detailed analysis
    print(f"\nTest 2: Detailed analysis")
    analysis = fractional_knapsack_detailed(items, 50)
    
    print(f"Total value: {analysis['total_value']:.2f}")
    print(f"Capacity used: {analysis['total_weight']:.2f}/{analysis['capacity']} ({analysis['capacity_used_percent']:.1f}%)")
    
    # Test case 3: Compare with different capacity
    print(f"\nTest 3: Different capacity (30)")
    total_value_30, selected_30 = fractional_knapsack(items, 30)
    print(f"Total value with capacity 30: {total_value_30:.2f}")
    print(f"✓ PASS" if total_value == 240 else f"Expected 240, got {total_value}")
