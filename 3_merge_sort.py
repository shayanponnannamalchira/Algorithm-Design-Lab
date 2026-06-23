
import time
import random
import matplotlib.pyplot as plt
import numpy as np


class MergeSortVisualizer:
    """Class to track and visualize the divide and conquer process"""
    def __init__(self):
        self.steps = []
        self.level = 0
    
    def record_step(self, arr, action):
        """Record each step of the algorithm"""
        self.steps.append({
            'level': self.level,
            'arr': arr.copy(),
            'action': action
        })


def merge(arr, left, mid, right, visualizer=None):
    """Merge two sorted subarrays"""
    left_arr = arr[left:mid + 1]
    right_arr = arr[mid + 1:right + 1]
    
    i = j = 0
    k = left
    
    # Merge the two sorted arrays
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    
    # Copy remaining elements
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1
    
    if visualizer:
        visualizer.record_step(arr, f"Merge [{left}:{right}]")


def merge_sort(arr, left=0, right=None, visualizer=None):
    """Merge Sort using divide and conquer approach"""
    if right is None:
        right = len(arr) - 1
    
    if left < right:
        mid = (left + right) // 2
        
        # Divide: Recursively sort left half
        merge_sort(arr, left, mid, visualizer)
        
        # Divide: Recursively sort right half
        merge_sort(arr, mid + 1, right, visualizer)
        
        # Conquer: Merge the sorted halves
        merge(arr, left, mid, right, visualizer)
    else:
        if visualizer:
            visualizer.record_step(arr, f"Base case [{left}]")
    
    return arr


def demonstrate_divide_and_conquer():
    """Demonstrate the divide and conquer process step by step"""
    print("\n" + "=" * 70)
    print("DIVIDE AND CONQUER DEMONSTRATION")
    print("=" * 70)
    
    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"\nOriginal Array: {arr}")
    print("\nProcess: Dividing and Conquering")
    print("-" * 70)
    
    visualizer = MergeSortVisualizer()
    sorted_arr = merge_sort(arr.copy(), visualizer=visualizer)
    
    print("\nDivide Phase (Breaking down into single elements):")
    for step in visualizer.steps[:10]:  # Show divide steps
        if "Base case" in step['action']:
            print(f"  Level {step['level']}: {step['action']} -> {step['arr']}")
    
    print("\nConquer Phase (Merging back in sorted order):")
    for step in visualizer.steps[-5:]:  # Show merge steps
        print(f"  {step['action']} -> {step['arr']}")
    
    print(f"\nFinal Sorted Array: {sorted_arr}")
    print(f"Verified: {sorted_arr == sorted(arr)}")


def measure_complexity():
    """Measure time complexity for various input sizes"""
    input_sizes = [100, 500, 1000, 2000, 5000, 10000, 20000]
    times_random = []
    times_sorted = []
    times_reverse = []
    
    print("\n" + "=" * 70)
    print("COMPLEXITY ANALYSIS")
    print("=" * 70)
    print("\nMeasuring Merge Sort Time Complexity...\n")
    print(f"{'Input Size':<15} {'Random (ms)':<15} {'Sorted (ms)':<15} {'Reverse (ms)':<15}")
    print("-" * 60)
    
    for size in input_sizes:
        # Case 1: Random list (Average Case)
        arr_random = [random.randint(1, 10000) for _ in range(size)]
        start = time.time()
        merge_sort(arr_random.copy())
        time_random = (time.time() - start) * 1000
        times_random.append(time_random)
        
        # Case 2: Already sorted (Best Case - still O(n log n) but fewer comparisons)
        arr_sorted = sorted(range(size))
        start = time.time()
        merge_sort(arr_sorted.copy())
        time_sorted = (time.time() - start) * 1000
        times_sorted.append(time_sorted)
        
        # Case 3: Reverse sorted (Worst Case)
        arr_reverse = sorted(range(size), reverse=True)
        start = time.time()
        merge_sort(arr_reverse.copy())
        time_reverse = (time.time() - start) * 1000
        times_reverse.append(time_reverse)
        
        print(f"{size:<15} {time_random:<15.4f} {time_sorted:<15.4f} {time_reverse:<15.4f}")
    
    return input_sizes, times_random, times_sorted, times_reverse


def plot_complexity(input_sizes, times_random, times_sorted, times_reverse):
    """Plot the complexity analysis with divide and conquer visualization"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: Time vs Input Size
    ax1 = axes[0, 0]
    ax1.plot(input_sizes, times_random, 'o-', label='Random Input', linewidth=2, markersize=7, color='#2E86AB')
    ax1.plot(input_sizes, times_sorted, 's-', label='Sorted Input (Best)', linewidth=2, markersize=7, color='#A23B72')
    ax1.plot(input_sizes, times_reverse, '^-', label='Reverse Sorted (Worst)', linewidth=2, markersize=7, color='#F18F01')
    ax1.set_xlabel('Input Size (n)', fontsize=11)
    ax1.set_ylabel('Time (milliseconds)', fontsize=11)
    ax1.set_title('Merge Sort: Time Complexity', fontsize=12, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Logarithmic scale
    ax2 = axes[0, 1]
    ax2.loglog(input_sizes, times_random, 'o-', label='Random Input', linewidth=2, markersize=7, color='#2E86AB')
    ax2.loglog(input_sizes, times_sorted, 's-', label='Sorted Input', linewidth=2, markersize=7, color='#A23B72')
    ax2.loglog(input_sizes, times_reverse, '^-', label='Reverse Sorted', linewidth=2, markersize=7, color='#F18F01')
    
    # Theoretical curves
    theoretical_nlogn = [n * np.log2(n) / 40000 for n in input_sizes]
    ax2.loglog(input_sizes, theoretical_nlogn, '--', label='O(n log n)', linewidth=2.5, color='green')
    
    ax2.set_xlabel('Input Size (n)', fontsize=11)
    ax2.set_ylabel('Time (milliseconds)', fontsize=11)
    ax2.set_title('Logarithmic Scale Analysis', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3, which='both')
    
    # Plot 3: Divide and Conquer Tree Visualization
    ax3 = axes[1, 0]
    ax3.axis('off')
    ax3.text(0.5, 0.95, 'Divide and Conquer Process', ha='center', fontsize=13, fontweight='bold', transform=ax3.transAxes)
    
    tree_text = """
    Original: [38, 27, 43, 3, 9, 82, 10]
    
    DIVIDE PHASE (Breaking into smaller subarrays):
    ┌─────────────────────────────────┐
    │  [38, 27, 43, 3, 9, 82, 10]    │ Level 0
    └─────────────────────────────────┘
           ↙                    ↖
    ┌──────────────┐      ┌──────────────┐
    │[38, 27, 43, 3]│    │[9, 82, 10]  │ Level 1
    └──────────────┘      └──────────────┘
      ↙        ↖            ↙        ↖
    ┌──────┐ ┌──────┐    ┌─────┐  ┌─────┐
    │[38]│ │[27,43,3]  │[9] │  │[82,10]│ Level 2
    └──────┘ └──────┘    └─────┘  └─────┘
            ...and so on...
    
    CONQUER PHASE (Merging sorted subarrays):
    [38] + [3, 27, 43] → [3, 27, 38, 43]
    [9] + [10, 82]  → [9, 10, 82]
    Final: [3, 9, 10, 27, 38, 43, 82]
    """
    
    ax3.text(0.05, 0.85, tree_text, fontsize=9, family='monospace', 
             transform=ax3.transAxes, verticalalignment='top')
    
    # Plot 4: Complexity Comparison
    ax4 = axes[1, 1]
    ax4.axis('off')
    complexity_text = """
    TIME COMPLEXITY ANALYSIS
    ─────────────────────────────────
    
    Best Case:    O(n log n)
    Average Case: O(n log n)
    Worst Case:   O(n log n)  ★
    
    SPACE COMPLEXITY: O(n)
    
    KEY CHARACTERISTICS:
    ──────────────────────
    ✓ Stable sort (preserves order)
    ✓ Always O(n log n) - predictable
    ✓ Requires O(n) extra space
    ✓ Not in-place (uses extra memory)
    ✓ Divide and Conquer paradigm
    ✓ Good for linked lists
    ✓ Excellent cache performance
    
    WHY O(n log n)?
    ───────────────
    • Dividing: log(n) levels deep
    • Merging: O(n) work per level
    • Total: n × log(n) operations
    """
    
    ax4.text(0.05, 0.95, complexity_text, fontsize=10, family='monospace',
             transform=ax4.transAxes, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))
    
    plt.tight_layout()
    plt.savefig('merge_sort_complexity.png', dpi=300, bbox_inches='tight')
    print("\n✓ Comprehensive analysis saved as 'merge_sort_complexity.png'")
    plt.show()


def test_merge_sort():
    """Test Merge Sort with various inputs"""
    print("=" * 70)
    print("MERGE SORT IMPLEMENTATION AND COMPLEXITY ANALYSIS")
    print("=" * 70)
    
    # Test cases
    print("\n--- Testing Merge Sort ---\n")
    
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [3, 1, 4, 1, 5, 9, 2, 6],
        [5],
        [],
        [1, 1, 1, 1],
    ]
    
    for arr in test_cases:
        original = arr.copy()
        sorted_arr = merge_sort(arr.copy())
        print(f"Original:  {original}")
        print(f"Sorted:    {sorted_arr}")
        print(f"Verified:  {sorted_arr == sorted(original)}\n")
    
    # Demonstrate divide and conquer
    demonstrate_divide_and_conquer()
    
    # Complexity analysis
    input_sizes, times_random, times_sorted, times_reverse = measure_complexity()
    
    # Plot results
    print("\n" + "=" * 70)
    print("GENERATING COMPLEXITY GRAPHS")
    print("=" * 70)
    plot_complexity(input_sizes, times_random, times_sorted, times_reverse)
    
    # Summary
    print("\n" + "=" * 70)
    print("MERGE SORT SUMMARY")
    print("=" * 70)
    print("""
DIVIDE AND CONQUER STRATEGY:
──────────────────────────
1. DIVIDE: Split array into halves recursively until single elements
2. CONQUER: Merge pairs of subarrays in sorted order
3. COMBINE: Build up to original size, maintaining sorted order

TIME COMPLEXITY:
────────────────
All cases: O(n log n)
• Tree depth: log₂(n) levels
• Work per level: O(n) comparisons and merges
• Total: n × log(n) = O(n log n)

SPACE COMPLEXITY:
─────────────────
O(n) - Requires temporary arrays for merging

ADVANTAGES:
───────────
✓ Guaranteed O(n log n) performance
✓ Stable sorting algorithm
✓ Excellent for large datasets
✓ Parallelizable (good for multi-core)
✓ Predictable performance

DISADVANTAGES:
──────────────
✗ Requires extra O(n) space
✗ Slower than Quick Sort in practice (constant factors)
✗ Not in-place (more memory overhead)
✗ Overkill for small arrays
    """)


if __name__ == "__main__":
    test_merge_sort()