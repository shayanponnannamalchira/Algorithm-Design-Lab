
import time
import random
import matplotlib.pyplot as plt
import numpy as np


class HeapVisualizer:
    """Class to visualize and track the heap structure"""
    def __init__(self):
        self.steps = []
    
    def record_step(self, arr, action):
        """Record each step of the algorithm"""
        self.steps.append({
            'arr': arr.copy(),
            'action': action
        })
    
    def visualize_heap_tree(self, arr):
        """Return a text representation of the heap as a tree"""
        if not arr:
            return "Empty heap"
        
        lines = []
        lines.append(f"Heap Array: {arr}")
        
        # Build tree visualization
        n = len(arr)
        level = 0
        index = 0
        while index < n:
            level_size = 2 ** level
            level_elements = []
            for i in range(level_size):
                if index < n:
                    level_elements.append(str(arr[index]))
                    index += 1
                else:
                    break
            lines.append("  " * level + " ".join(level_elements))
            level += 1
        
        return "\n".join(lines)


def heapify(arr, n, i, visualizer=None):
    """Maintain max heap property"""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    # Find largest among root, left child, and right child
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    # If largest is not root, swap and recursively heapify
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        if visualizer:
            visualizer.record_step(arr, f"Heapify: swap arr[{i}] and arr[{largest}]")
        heapify(arr, n, largest, visualizer)


def build_max_heap(arr, visualizer=None):
    """Build a max heap from the array"""
    n = len(arr)
    
    # Start from last non-leaf node and heapify each node
    for i in range(n // 2 - 1, -1, -1):
        if visualizer:
            visualizer.record_step(arr, f"Building heap: heapifying node {i}")
        heapify(arr, n, i, visualizer)


def heap_sort(arr, visualizer=None):
    """Heap Sort algorithm"""
    if visualizer:
        visualizer.record_step(arr.copy(), "Initial array")
    
    n = len(arr)
    
    # Build max heap
    build_max_heap(arr, visualizer)
    
    if visualizer:
        visualizer.record_step(arr, "Max heap built")
    
    # Extract elements one by one from heap
    for i in range(n - 1, 0, -1):
        # Swap root (max) with last element
        arr[0], arr[i] = arr[i], arr[0]
        if visualizer:
            visualizer.record_step(arr, f"Swap max element to position {i}")
        
        # Heapify reduced heap
        heapify(arr, i, 0, visualizer)
    
    return arr


def demonstrate_heap_sort():
    """Demonstrate heap sort step by step"""
    print("\n" + "=" * 70)
    print("HEAP SORT DEMONSTRATION")
    print("=" * 70)
    
    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"\nOriginal Array: {arr}")
    print("\n1. BUILD MAX HEAP PHASE:")
    print("-" * 70)
    
    visualizer = HeapVisualizer()
    arr_copy = arr.copy()
    build_max_heap(arr_copy, visualizer)
    
    print(f"After building max heap: {arr_copy}")
    print("\nHeap structure (tree):")
    for step in visualizer.steps[-3:]:
        print(f"  {step['arr']}")
    
    print("\n2. EXTRACT AND SORT PHASE:")
    print("-" * 70)
    
    visualizer2 = HeapVisualizer()
    sorted_arr = heap_sort(arr.copy(), visualizer2)
    
    print(f"Extraction steps:")
    for step in visualizer2.steps[-5:]:
        print(f"  {step['action']:<30} -> {step['arr']}")
    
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
    print("\nMeasuring Heap Sort Time Complexity...\n")
    print(f"{'Input Size':<15} {'Random (ms)':<15} {'Sorted (ms)':<15} {'Reverse (ms)':<15}")
    print("-" * 60)
    
    for size in input_sizes:
        # Case 1: Random list
        arr_random = [random.randint(1, 10000) for _ in range(size)]
        start = time.time()
        heap_sort(arr_random.copy())
        time_random = (time.time() - start) * 1000
        times_random.append(time_random)
        
        # Case 2: Already sorted
        arr_sorted = sorted(range(size))
        start = time.time()
        heap_sort(arr_sorted.copy())
        time_sorted = (time.time() - start) * 1000
        times_sorted.append(time_sorted)
        
        # Case 3: Reverse sorted
        arr_reverse = sorted(range(size), reverse=True)
        start = time.time()
        heap_sort(arr_reverse.copy())
        time_reverse = (time.time() - start) * 1000
        times_reverse.append(time_reverse)
        
        print(f"{size:<15} {time_random:<15.4f} {time_sorted:<15.4f} {time_reverse:<15.4f}")
    
    return input_sizes, times_random, times_sorted, times_reverse


def plot_complexity(input_sizes, times_random, times_sorted, times_reverse):
    """Plot the complexity analysis"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: Time vs Input Size
    ax1 = axes[0, 0]
    ax1.plot(input_sizes, times_random, 'o-', label='Random Input', linewidth=2, markersize=7, color='#FF6B6B')
    ax1.plot(input_sizes, times_sorted, 's-', label='Sorted Input', linewidth=2, markersize=7, color='#4ECDC4')
    ax1.plot(input_sizes, times_reverse, '^-', label='Reverse Sorted', linewidth=2, markersize=7, color='#FFE66D')
    ax1.set_xlabel('Input Size (n)', fontsize=11)
    ax1.set_ylabel('Time (milliseconds)', fontsize=11)
    ax1.set_title('Heap Sort: Time Complexity', fontsize=12, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Logarithmic scale
    ax2 = axes[0, 1]
    ax2.loglog(input_sizes, times_random, 'o-', label='Random Input', linewidth=2, markersize=7, color='#FF6B6B')
    ax2.loglog(input_sizes, times_sorted, 's-', label='Sorted Input', linewidth=2, markersize=7, color='#4ECDC4')
    ax2.loglog(input_sizes, times_reverse, '^-', label='Reverse Sorted', linewidth=2, markersize=7, color='#FFE66D')
    
    # Theoretical curve
    theoretical_nlogn = [n * np.log2(n) / 40000 for n in input_sizes]
    ax2.loglog(input_sizes, theoretical_nlogn, '--', label='O(n log n)', linewidth=2.5, color='green')
    
    ax2.set_xlabel('Input Size (n)', fontsize=11)
    ax2.set_ylabel('Time (milliseconds)', fontsize=11)
    ax2.set_title('Logarithmic Scale Analysis', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3, which='both')
    
    # Plot 3: Heap Structure Visualization
    ax3 = axes[1, 0]
    ax3.axis('off')
    ax3.text(0.5, 0.95, 'Heap Sort Process', ha='center', fontsize=13, fontweight='bold', transform=ax3.transAxes)
    
    heap_text = """
    PHASE 1: BUILD MAX HEAP
    ─────────────────────────
    Original:     [38, 27, 43, 3, 9, 82, 10]
    After build:  [82, 27, 43, 3, 9, 38, 10]
    
          82                 (max element at root)
         /  \\
       27    43
      / \\   / \\
     3   9 38  10
    
    PHASE 2: EXTRACT AND HEAPIFY
    ────────────────────────────
    Step 1: Extract 82 → [10, 27, 43, 3, 9, 38, 82]
    Step 2: Extract 43 → [38, 27, 10, 3, 9, 43, 82]
    Step 3: Extract 38 → [9, 27, 10, 3, 38, 43, 82]
    ...continues...
    
    Final:        [3, 9, 10, 27, 38, 43, 82] ✓ Sorted!
    """
    
    ax3.text(0.05, 0.85, heap_text, fontsize=9, family='monospace', 
             transform=ax3.transAxes, verticalalignment='top')
    
    # Plot 4: Complexity Information
    ax4 = axes[1, 1]
    ax4.axis('off')
    
    complexity_info = """
    TIME COMPLEXITY ANALYSIS
    ─────────────────────────────────
    
    Best Case:      O(n log n)
    Average Case:   O(n log n)
    Worst Case:     O(n log n)  ★
    
    SPACE COMPLEXITY: O(1)
    ✓ In-place sorting (only O(1) extra space)
    
    KEY CHARACTERISTICS:
    ──────────────────────
    ✓ Guaranteed O(n log n) always
    ✓ In-place sorting algorithm
    ✓ Not stable (changes relative order)
    ✓ Better cache performance than Merge Sort
    ✓ Uses implicit binary tree structure
    
    WHY O(n log n)?
    ───────────────
    • Build heap:       O(n)
    • Extract n times:  O(n log n)
                         (log n per extraction)
    • Total:            O(n log n)
    
    HEAP OPERATIONS:
    ────────────────
    • Parent of i:   (i-1)/2
    • Left child:    2i+1
    • Right child:   2i+2
    """
    
    ax4.text(0.05, 0.95, complexity_info, fontsize=9, family='monospace',
             transform=ax4.transAxes, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
    
    plt.tight_layout()
    plt.savefig('heap_sort_complexity.png', dpi=300, bbox_inches='tight')
    print("\n✓ Comprehensive analysis saved as 'heap_sort_complexity.png'")
    plt.show()


def test_heap_sort():
    """Test Heap Sort with various inputs"""
    print("=" * 70)
    print("HEAP SORT IMPLEMENTATION AND COMPLEXITY ANALYSIS")
    print("=" * 70)
    
    # Test cases
    print("\n--- Testing Heap Sort ---\n")
    
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [3, 1, 4, 1, 5, 9, 2, 6],
        [5],
        [],
        [1, 1, 1, 1],
        [100, 50, 75, 25, 90, 10, 80],
    ]
    
    for arr in test_cases:
        original = arr.copy()
        sorted_arr = heap_sort(arr.copy())
        print(f"Original:  {original}")
        print(f"Sorted:    {sorted_arr}")
        print(f"Verified:  {sorted_arr == sorted(original)}\n")
    
    # Demonstrate heap sort process
    demonstrate_heap_sort()
    
    # Complexity analysis
    input_sizes, times_random, times_sorted, times_reverse = measure_complexity()
    
    # Plot results
    print("\n" + "=" * 70)
    print("GENERATING COMPLEXITY GRAPHS")
    print("=" * 70)
    plot_complexity(input_sizes, times_random, times_sorted, times_reverse)
    
    # Summary
    print("\n" + "=" * 70)
    print("HEAP SORT SUMMARY")
    print("=" * 70)
    print("""
ALGORITHM OVERVIEW:
───────────────────
Heap Sort uses the heap data structure to sort elements efficiently.
It works in two main phases:
  1. Build a max heap from the input array
  2. Repeatedly extract the maximum element and place it at the end

TIME COMPLEXITY:
────────────────
All Cases: O(n log n)
• Building heap:    O(n)      - Construct heap in linear time
• Extracting nodes: O(n log n) - Extract n nodes, each O(log n)
• Total:            O(n log n)

This is consistent across all input distributions, making it very
predictable and reliable for large datasets.

SPACE COMPLEXITY:
─────────────────
O(1) - Only uses constant extra space (in-place algorithm)
This is an advantage over Merge Sort which needs O(n) space.

ADVANTAGES:
───────────
✓ Guaranteed O(n log n) in all cases
✓ In-place sorting (minimal extra memory)
✓ Good for real-time systems (predictable performance)
✓ Cache-friendly memory access pattern
✓ No worst-case degradation
✓ Good for systems with memory constraints

DISADVANTAGES:
──────────────
✗ Not stable (doesn't preserve order of equal elements)
✗ Generally slower than Quick Sort in practice
✗ Poor cache locality compared to simpler algorithms
✗ More complex implementation
✗ Typically slower than Merge Sort for comparable data

HEAP STRUCTURE:
───────────────
• Binary tree representation in array form
• Parent of element at index i: (i-1)/2
• Left child of element at i: 2i+1
• Right child of element at i: 2i+2
• Max heap property: parent >= children

USE CASES:
──────────
• Priority queues
• Real-time systems requiring predictable performance
• Embedded systems with limited memory
• When you need guaranteed O(n log n) performance
• Top-k problems (finding k largest/smallest elements)
    """)


if __name__ == "__main__":
    test_heap_sort()
