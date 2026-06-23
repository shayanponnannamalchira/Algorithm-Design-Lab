import time
import random
import matplotlib.pyplot as plt
import numpy as np


def partition(arr, low, high):
    """Partition the array using median-of-three pivot selection"""
    # Median-of-three pivot selection to avoid worst case
    mid = (low + high) // 2
    if arr[low] > arr[mid]:
        arr[low], arr[mid] = arr[mid], arr[low]
    if arr[mid] > arr[high]:
        arr[mid], arr[high] = arr[high], arr[mid]
    if arr[low] > arr[mid]:
        arr[low], arr[mid] = arr[mid], arr[low]
    
    pivot = arr[mid]
    arr[mid], arr[high] = arr[high], arr[mid]
    
    i = low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low=0, high=None):
    """Quick Sort algorithm with median-of-three pivot selection"""
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)
    
    return arr


def measure_complexity():
    """Measure time complexity for various input sizes"""
    input_sizes = [100, 500, 1000, 2000, 5000, 10000, 20000]
    times_random = []
    times_sorted = []
    times_reverse = []
    
    print("Measuring Quick Sort Complexity...\n")
    print(f"{'Input Size':<15} {'Random (ms)':<15} {'Sorted (ms)':<15} {'Reverse (ms)':<15}")
    print("-" * 60)
    
    for size in input_sizes:
        # Best case: random list
        arr_random = [random.randint(1, 10000) for _ in range(size)]
        start = time.time()
        quick_sort(arr_random.copy())
        time_random = (time.time() - start) * 1000
        times_random.append(time_random)
        
        # Average case: already sorted
        arr_sorted = sorted(range(size))
        start = time.time()
        quick_sort(arr_sorted.copy())
        time_sorted = (time.time() - start) * 1000
        times_sorted.append(time_sorted)
        
        # Worst case: reverse sorted
        arr_reverse = sorted(range(size), reverse=True)
        start = time.time()
        quick_sort(arr_reverse.copy())
        time_reverse = (time.time() - start) * 1000
        times_reverse.append(time_reverse)
        
        print(f"{size:<15} {time_random:<15.4f} {time_sorted:<15.4f} {time_reverse:<15.4f}")
    
    return input_sizes, times_random, times_sorted, times_reverse


def plot_complexity(input_sizes, times_random, times_sorted, times_reverse):
    """Plot the complexity analysis"""
    plt.figure(figsize=(12, 5))
    
    # Plot 1: Time vs Input Size
    plt.subplot(1, 2, 1)
    plt.plot(input_sizes, times_random, 'o-', label='Random Input (Best/Average)', linewidth=2, markersize=6)
    plt.plot(input_sizes, times_sorted, 's-', label='Sorted Input', linewidth=2, markersize=6)
    plt.plot(input_sizes, times_reverse, '^-', label='Reverse Sorted (Worst)', linewidth=2, markersize=6)
    plt.xlabel('Input Size (n)', fontsize=12)
    plt.ylabel('Time (milliseconds)', fontsize=12)
    plt.title('Quick Sort: Time Complexity Analysis', fontsize=13, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Logarithmic scale (to show O(n log n) better)
    plt.subplot(1, 2, 2)
    plt.loglog(input_sizes, times_random, 'o-', label='Random Input', linewidth=2, markersize=6)
    plt.loglog(input_sizes, times_sorted, 's-', label='Sorted Input', linewidth=2, markersize=6)
    plt.loglog(input_sizes, times_reverse, '^-', label='Reverse Sorted', linewidth=2, markersize=6)
    
    # Plot theoretical O(n log n) and O(n²)
    theoretical_nlogn = [n * np.log2(n) / 50000 for n in input_sizes]
    theoretical_n2 = [n * n / 5000000 for n in input_sizes]
    plt.loglog(input_sizes, theoretical_nlogn, '--', label='O(n log n)', linewidth=2, color='green')
    plt.loglog(input_sizes, theoretical_n2, '--', label='O(n²)', linewidth=2, color='red')
    
    plt.xlabel('Input Size (n)', fontsize=12)
    plt.ylabel('Time (milliseconds)', fontsize=12)
    plt.title('Quick Sort: Logarithmic Scale', fontsize=13, fontweight='bold')
    plt.legend(fontsize=9)
    plt.grid(True, alpha=0.3, which='both')
    
    plt.tight_layout()
    plt.savefig('quick_sort_complexity.png', dpi=300, bbox_inches='tight')
    print("\n✓ Graph saved as 'quick_sort_complexity.png'")
    plt.show()


def test_quick_sort():
    """Test Quick Sort with sample inputs"""
    print("=" * 70)
    print("QUICK SORT IMPLEMENTATION AND COMPLEXITY ANALYSIS")
    print("=" * 70)
    
    # Test cases
    print("\n--- Testing Quick Sort ---\n")
    
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [3, 1, 4, 1, 5, 9, 2, 6],
        [5],
        [],
    ]
    
    for arr in test_cases:
        original = arr.copy()
        sorted_arr = quick_sort(arr.copy())
        print(f"Original:  {original}")
        print(f"Sorted:    {sorted_arr}")
        print(f"Verified:  {sorted_arr == sorted(original)}\n")
    
    # Complexity analysis
    print("\n" + "=" * 70)
    print("COMPLEXITY ANALYSIS")
    print("=" * 70)
    input_sizes, times_random, times_sorted, times_reverse = measure_complexity()
    
    # Plot results
    print("\n" + "=" * 70)
    print("GENERATING COMPLEXITY GRAPHS")
    print("=" * 70)
    plot_complexity(input_sizes, times_random, times_sorted, times_reverse)
    
    # Summary
    print("\n" + "=" * 70)
    print("COMPLEXITY SUMMARY")
    print("=" * 70)
    print("""
Time Complexity:
  - Best Case:    O(n log n)  - When pivot divides array into balanced halves
  - Average Case: O(n log n)  - Random partitioning
  - Worst Case:   O(n²)       - When pivot is always smallest/largest (rare)

Space Complexity:
  - O(log n) - Due to recursion stack depth

Characteristics:
  ✓ In-place sorting (minimal extra space)
  ✓ Not stable (may change relative order of equal elements)
  ✓ Cache-friendly (good locality of reference)
  ✓ Average case faster than Merge Sort due to lower constant factors
  ✓ Practical choice for most real-world applications
    """)


if __name__ == "__main__":
    test_quick_sort()