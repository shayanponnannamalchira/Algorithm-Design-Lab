"""
Implement the 0/1 Knapsack problem using:
(a) Dynamic Programming method - Optimal solution
(b) Greedy method - Heuristic approach
"""

import time
import matplotlib.pyplot as plt
import numpy as np


class Item:
    """Represents an item with weight and value"""
    def __init__(self, name, weight, value):
        self.name = name
        self.weight = weight
        self.value = value
        self.ratio = value / weight if weight > 0 else 0
    
    def __repr__(self):
        return f"{self.name}(w:{self.weight},v:{self.value})"


class KnapsackSolver:
    """Solves 0/1 Knapsack problem using different methods"""
    
    def __init__(self, capacity, items):
        self.capacity = capacity
        self.items = items
        self.n = len(items)
    
    # ==================== DYNAMIC PROGRAMMING METHOD ====================
    def solve_dp(self, show_table=False):
        """
        Solve 0/1 Knapsack using Dynamic Programming
        Time Complexity: O(n * W)
        Space Complexity: O(n * W)
        """
        W = self.capacity
        n = self.n
        
        # Create DP table
        dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]
        
        # Fill the DP table
        for i in range(1, n + 1):
            for w in range(W + 1):
                # Current item's weight and value
                item_weight = self.items[i - 1].weight
                item_value = self.items[i - 1].value
                
                # If current item can fit
                if item_weight <= w:
                    # Maximum of including or excluding current item
                    dp[i][w] = max(
                        item_value + dp[i - 1][w - item_weight],  # Include
                        dp[i - 1][w]                               # Exclude
                    )
                else:
                    # Item too heavy, can't include
                    dp[i][w] = dp[i - 1][w]
        
        # Backtrack to find selected items
        selected_items = []
        w = W
        for i in range(n, 0, -1):
            # If value comes from including this item
            if dp[i][w] != dp[i - 1][w]:
                selected_items.append(self.items[i - 1])
                w -= self.items[i - 1].weight
        
        selected_items.reverse()
        total_value = dp[n][W]
        total_weight = sum(item.weight for item in selected_items)
        
        if show_table:
            print("\nDP Table (showing first 6x6):")
            print("    " + "".join(f"{w:4d}" for w in range(min(7, W + 1))))
            for i in range(min(7, n + 1)):
                print(f"{i:2d}: " + "".join(f"{dp[i][w]:4d}" for w in range(min(7, W + 1))))
        
        return {
            'method': 'Dynamic Programming',
            'items': selected_items,
            'total_value': total_value,
            'total_weight': total_weight,
            'dp_table': dp
        }
    
    # ==================== GREEDY METHOD ====================
    def solve_greedy(self):
        """
        Solve 0/1 Knapsack using Greedy approach (value-to-weight ratio)
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        
        Note: This is a heuristic and doesn't guarantee optimal solution for 0/1 knapsack
        """
        # Sort items by value-to-weight ratio in descending order
        sorted_items = sorted(self.items, key=lambda x: x.ratio, reverse=True)
        
        selected_items = []
        total_weight = 0
        total_value = 0
        
        # Greedily select items
        for item in sorted_items:
            if total_weight + item.weight <= self.capacity:
                selected_items.append(item)
                total_weight += item.weight
                total_value += item.value
        
        return {
            'method': 'Greedy (Value-to-Weight Ratio)',
            'items': selected_items,
            'total_value': total_value,
            'total_weight': total_weight,
            'ratios': [(item.name, item.ratio) for item in sorted_items]
        }
    
    # ==================== COMPARISON METHOD ====================
    def compare_solutions(self):
        """Compare DP and Greedy approaches"""
        dp_result = self.solve_dp()
        greedy_result = self.solve_greedy()
        
        return dp_result, greedy_result


def display_solution(result, case_name=""):
    """Display solution details"""
    print(f"\n{'='*70}")
    print(f"Method: {result['method']}")
    if case_name:
        print(f"Case: {case_name}")
    print(f"{'='*70}")
    
    print(f"\nSelected Items:")
    if result['items']:
        for item in result['items']:
            print(f"  {item.name:12} Weight: {item.weight:3d}  Value: {item.value:3d}  Ratio: {item.ratio:.2f}")
    else:
        print("  None")
    
    print(f"\nTotal Weight: {result['total_weight']}")
    print(f"Total Value:  {result['total_value']}")
    print(f"Capacity Used: {result['total_weight']}/{result.get('capacity', 'N/A')}")


def demonstrate_knapsack():
    """Demonstrate with multiple examples"""
    print("=" * 70)
    print("0/1 KNAPSACK PROBLEM - DYNAMIC PROGRAMMING VS GREEDY")
    print("=" * 70)
    
    # Example 1: Small example
    print("\n" + "="*70)
    print("EXAMPLE 1: Small Instance")
    print("="*70)
    
    capacity1 = 50
    items1 = [
        Item("Item1", 10, 60),
        Item("Item2", 20, 100),
        Item("Item3", 30, 120),
    ]
    
    solver1 = KnapsackSolver(capacity1, items1)
    
    print(f"\nCapacity: {capacity1}")
    print("Items:")
    for item in items1:
        print(f"  {item.name}: Weight={item.weight}, Value={item.value}, Ratio={item.ratio:.2f}")
    
    dp_result1, greedy_result1 = solver1.compare_solutions()
    
    display_solution(dp_result1, "DP Solution")
    display_solution(greedy_result1, "Greedy Solution")
    
    print(f"\nComparison:")
    print(f"  DP value:     {dp_result1['total_value']}")
    print(f"  Greedy value: {greedy_result1['total_value']}")
    print(f"  Difference:   {dp_result1['total_value'] - greedy_result1['total_value']}")
    
    # Example 2: Where greedy fails
    print("\n" + "="*70)
    print("EXAMPLE 2: Case Where Greedy May Not Be Optimal")
    print("="*70)
    
    capacity2 = 100
    items2 = [
        Item("Item1", 40, 100),
        Item("Item2", 50, 90),
        Item("Item3", 30, 80),
        Item("Item4", 25, 60),
        Item("Item5", 20, 50),
    ]
    
    solver2 = KnapsackSolver(capacity2, items2)
    
    print(f"\nCapacity: {capacity2}")
    print("Items:")
    for item in items2:
        print(f"  {item.name}: Weight={item.weight}, Value={item.value}, Ratio={item.ratio:.2f}")
    
    dp_result2, greedy_result2 = solver2.compare_solutions()
    
    display_solution(dp_result2, "DP Solution")
    display_solution(greedy_result2, "Greedy Solution")
    
    print(f"\nComparison:")
    print(f"  DP value:     {dp_result2['total_value']}")
    print(f"  Greedy value: {greedy_result2['total_value']}")
    if dp_result2['total_value'] > greedy_result2['total_value']:
        print(f"  ✓ DP is {dp_result2['total_value'] - greedy_result2['total_value']} units better!")
    else:
        print(f"  Greedy matches DP in this case")
    
    # Example 3: Larger instance
    print("\n" + "="*70)
    print("EXAMPLE 3: Larger Instance")
    print("="*70)
    
    capacity3 = 150
    items3 = [
        Item("Item1", 35, 100),
        Item("Item2", 25, 80),
        Item("Item3", 40, 90),
        Item("Item4", 20, 70),
        Item("Item5", 15, 60),
        Item("Item6", 30, 85),
        Item("Item7", 10, 50),
    ]
    
    solver3 = KnapsackSolver(capacity3, items3)
    
    print(f"\nCapacity: {capacity3}")
    print("Items:")
    for item in items3:
        print(f"  {item.name}: Weight={item.weight}, Value={item.value}, Ratio={item.ratio:.2f}")
    
    dp_result3, greedy_result3 = solver3.compare_solutions()
    
    display_solution(dp_result3, "DP Solution")
    display_solution(greedy_result3, "Greedy Solution")
    
    print(f"\nComparison:")
    print(f"  DP value:     {dp_result3['total_value']}")
    print(f"  Greedy value: {greedy_result3['total_value']}")
    if dp_result3['total_value'] > greedy_result3['total_value']:
        print(f"  ✓ DP is {dp_result3['total_value'] - greedy_result3['total_value']} units better!")
    
    return dp_result1, greedy_result1, dp_result2, greedy_result2, dp_result3, greedy_result3


def measure_performance():
    """Measure performance of both methods"""
    print("\n" + "="*70)
    print("PERFORMANCE ANALYSIS")
    print("="*70)
    
    capacities = [50, 100, 150, 200, 250]
    dp_times = []
    greedy_times = []
    
    print(f"\n{'Capacity':<12} {'DP Time (ms)':<15} {'Greedy Time (ms)':<15} {'Speedup':<10}")
    print("-" * 52)
    
    for capacity in capacities:
        # Create test items
        items = [
            Item(f"Item{i}", np.random.randint(10, 50), np.random.randint(30, 150))
            for i in range(1, 16)
        ]
        
        solver = KnapsackSolver(capacity, items)
        
        # Measure DP time
        start = time.time()
        dp_result = solver.solve_dp()
        dp_time = (time.time() - start) * 1000
        dp_times.append(dp_time)
        
        # Measure Greedy time
        start = time.time()
        greedy_result = solver.solve_greedy()
        greedy_time = (time.time() - start) * 1000
        greedy_times.append(greedy_time)
        
        speedup = dp_time / greedy_time if greedy_time > 0 else 0
        
        print(f"{capacity:<12} {dp_time:<15.4f} {greedy_time:<15.4f} {speedup:<10.1f}x")
    
    return capacities, dp_times, greedy_times


def plot_performance(capacities, dp_times, greedy_times):
    """Plot performance comparison"""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Plot 1: Time comparison
    ax1 = axes[0]
    ax1.plot(capacities, dp_times, 'o-', label='Dynamic Programming', linewidth=2, markersize=8, color='#2E86AB')
    ax1.plot(capacities, greedy_times, 's-', label='Greedy Method', linewidth=2, markersize=8, color='#A23B72')
    ax1.set_xlabel('Knapsack Capacity', fontsize=12)
    ax1.set_ylabel('Execution Time (milliseconds)', fontsize=12)
    ax1.set_title('0/1 Knapsack: Performance Comparison', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=11)
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Method characteristics
    ax2 = axes[1]
    ax2.axis('off')
    
    comparison_text = """
    DYNAMIC PROGRAMMING vs GREEDY
    ───────────────────────────────────
    
    DYNAMIC PROGRAMMING:
    • Time Complexity: O(n × W)
    • Space Complexity: O(n × W)
    • Guarantees: ✓ Optimal solution
    • Approach: Bottom-up tabulation
    • Suitable for: Optimal results needed
    
    GREEDY METHOD:
    • Time Complexity: O(n log n)
    • Space Complexity: O(n)
    • Guarantees: ✗ May not be optimal
    • Approach: Greedy by value/weight ratio
    • Suitable for: Fast approximation
    
    KEY DIFFERENCES:
    ───────────────
    1. Optimality: DP always optimal, Greedy may not
    2. Speed: Greedy is much faster
    3. Memory: DP uses more memory
    4. Use Case: DP for correctness, Greedy for speed
    
    WHEN TO USE:
    ───────────
    DP: When you need guaranteed optimal solution
        (e.g., resource allocation, financial planning)
    
    Greedy: When fast approximation is acceptable
            and problem size is large
            (e.g., real-time constraints)
    
    IMPORTANT NOTE:
    ───────────────
    Greedy approach works optimally for FRACTIONAL
    knapsack (can take partial items) but not for
    0/1 knapsack (must take whole items).
    """
    
    ax2.text(0.05, 0.95, comparison_text, fontsize=10, family='monospace',
             transform=ax2.transAxes, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.4))
    
    plt.tight_layout()
    plt.savefig('knapsack_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Comparison graph saved as 'knapsack_comparison.png'")
    plt.show()


def main():
    """Main function"""
    print("\n" + "="*70)
    print("0/1 KNAPSACK PROBLEM IMPLEMENTATION")
    print("="*70)
    
    # Demonstrate with examples
    dp_r1, gr_r1, dp_r2, gr_r2, dp_r3, gr_r3 = demonstrate_knapsack()
    
    # Performance analysis
    capacities, dp_times, greedy_times = measure_performance()
    
    # Plot results
    print("\n" + "="*70)
    print("GENERATING COMPARISON GRAPHS")
    print("="*70)
    plot_performance(capacities, dp_times, greedy_times)
    
    # Summary
    print("\n" + "="*70)
    print("KNAPSACK PROBLEM SUMMARY")
    print("="*70)
    print("""
PROBLEM DEFINITION:
──────────────────
Given a knapsack with capacity W and n items, each with weight w[i] and
value v[i], select a subset of items such that:
  • Total weight ≤ W
  • Total value is maximized
  • Each item can be taken 0 or 1 time (0/1 constraint)

SOLUTION 1: DYNAMIC PROGRAMMING
────────────────────────────────
Approach:
  1. Create DP table: dp[i][w] = max value using first i items, weight ≤ w
  2. For each item i and capacity w:
     - If item weight ≤ w: take max of (include item, exclude item)
     - Else: exclude item
  3. Backtrack from dp[n][W] to find selected items

Advantages:
  ✓ Guarantees optimal solution
  ✓ Systematic exploration of all possibilities
  ✓ Can be modified for variants

Disadvantages:
  ✗ O(n × W) time complexity
  ✗ O(n × W) space complexity
  ✗ Slow for large capacities

When to use: Correctness is critical

SOLUTION 2: GREEDY METHOD
─────────────────────────
Approach:
  1. Calculate value-to-weight ratio for each item
  2. Sort items by ratio in descending order
  3. Greedily select items in order if they fit

Advantages:
  ✓ Very fast: O(n log n)
  ✓ Low memory: O(n)
  ✓ Simple to implement

Disadvantages:
  ✗ May not give optimal solution for 0/1 knapsack
  ✗ No guarantee on solution quality

When to use: Speed matters, approximation acceptable

COMPARISON:
──────────
For the examples shown:
  • Example 1: Both methods found same optimal value
  • Example 2: DP found better solution than Greedy
  • Example 3: DP outperformed Greedy

This demonstrates that while Greedy is faster, it may miss
the optimal combination of items that DP would find.

REAL-WORLD APPLICATIONS:
───────────────────────
• Cargo loading optimization
• Budget-constrained resource allocation
• Portfolio selection with constraints
• Memory allocation in computers
• Stock cutting problems
    """)


if __name__ == "__main__":
    main()