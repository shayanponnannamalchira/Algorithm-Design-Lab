import numpy as np
import time
import matplotlib.pyplot as plt

def next_power_of_2(n):
    return 1 if n == 0 else 2**(n - 1).bit_length()

def strassen_recursive(A, B):
    n = len(A)
    # Base case threshold: Strassen is slower than NumPy at small scales
    if n <= 32:
        return np.dot(A, B)
    
    mid = n // 2
    a11, a12 = A[:mid, :mid], A[:mid, mid:]
    a21, a22 = A[mid:, :mid], A[mid:, mid:]
    b11, b12 = B[:mid, :mid], B[:mid, mid:]
    b21, b22 = B[mid:, :mid], B[mid:, mid:]
    
    # Strassen's 7 multiplications
    m1 = strassen_recursive(a11 + a22, b11 + b22)
    m2 = strassen_recursive(a21 + a22, b11)
    m3 = strassen_recursive(a11, b12 - b22)
    m4 = strassen_recursive(a22, b21 - b11)
    m5 = strassen_recursive(a11 + a12, b22)
    m6 = strassen_recursive(a21 - a11, b11 + b12)
    m7 = strassen_recursive(a12 - a22, b21 + b22)
    
    # Combining results
    c11 = m1 + m4 - m5 + m7
    c12 = m3 + m5
    c21 = m2 + m4
    c22 = m1 - m2 + m3 + m6
    
    C = np.zeros((n, n))
    C[:mid, :mid], C[:mid, mid:] = c11, c12
    C[mid:, :mid], C[mid:, mid:] = c21, c22
    return C

def strassen_multiply(A, B):
    orig_rows_a, orig_cols_a = A.shape
    orig_rows_b, orig_cols_b = B.shape
    
    # Calculate padding size
    max_dim = max(orig_rows_a, orig_cols_a, orig_rows_b, orig_cols_b)
    n = next_power_of_2(max_dim)
    
    A_pad = np.zeros((n, n))
    B_pad = np.zeros((n, n))
    A_pad[:orig_rows_a, :orig_cols_a] = A
    B_pad[:orig_rows_b, :orig_cols_b] = B
    
    result_pad = strassen_recursive(A_pad, B_pad)
    return result_pad[:orig_rows_a, :orig_cols_b]

def run_analysis():
    # Test sizes
    sizes = [16, 32, 64, 128, 256, 512]
    str_times = []
    
    print(f"{'Size (n)':>10} | {'Strassen Time (s)':>20}")
    print("-" * 35)
    
    for s in sizes:
        A_bench = np.random.uniform(0, 100, (s, s))
        B_bench = np.random.uniform(0, 100, (s, s))
        
        # Benchmark Strassen
        t_start = time.time()
        _ = strassen_multiply(A_bench, B_bench)
        str_t = time.time() - t_start
        str_times.append(str_t)
        
        print(f"{s:<10} | {str_t:>20.5f}")
    
    # Theoretical O(n^log2(7)) calculation
    theoretical_growth = [s**2.807 for s in sizes]
    
    # Scaling factor to align theoretical curve with actual data for Graph 1
    scale = str_times[-1] / theoretical_growth[-1]
    scaled_theo = [t * scale for t in theoretical_growth]
    
    # Ratio calculation for Graph 2 (Verification: actual time / theoretical growth)
    ratios = [actual / theo for actual, theo in zip(str_times, theoretical_growth)]
    
    # --- Plotting ---
    plt.figure(figsize=(14, 6))
    
    # Graph 1: Complexity (Time vs Size)
    plt.subplot(1, 2, 1)
    plt.plot(sizes, str_times, color='blue', marker='o', linestyle='-', label='Actual Strassen Time')
    plt.plot(sizes, scaled_theo, color='green', linestyle='--', label='Theoretical Growth ($O(n^{2.807})$)')
    plt.title('Graph 1: Complexity (Time vs Size)')
    plt.xlabel('Matrix Size (n x n)')
    plt.ylabel('Time (seconds)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Graph 2: Verification (Size vs Ratio)
    plt.subplot(1, 2, 2)
    plt.plot(sizes, ratios, color='purple', marker='s', linestyle='-', label='Time / $n^{2.807}$')
    plt.axhline(y=scale, color='gray', linestyle=':', label='Asymptotic Constant')
    plt.title('Graph 2: Verification (Size vs Ratio)')
    plt.xlabel('Matrix Size (n x n)')
    plt.ylabel('Ratio (Actual Time / Theoretical Growth)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_analysis()
