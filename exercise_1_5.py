"""
Exercise 1.5: Write a program for N × N matrix multiplication.
Compute the running times for different sizes of N, for:
0 < N <= 1000
Step size = 10
Plot your results using matplotlib.
"""

import time
import random
import matplotlib.pyplot as plt
import numpy as np


def matrix_multiply_naive(A, B):
    """
    Naive implementation of matrix multiplication.
    
    Time Complexity: O(n^3)
    
    Args:
        A: First matrix (n x n)
        B: Second matrix (n x n)
    
    Returns:
        Result matrix C = A × B
    """
    n = len(A)
    C = [[0 for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    
    return C


def generate_random_matrix(n):
    """Generate a random n x n matrix."""
    return [[random.random() for _ in range(n)] for _ in range(n)]


def measure_multiplication_time(n, use_numpy=False):
    """
    Measure the time taken to multiply two n x n matrices.
    
    Args:
        n: Size of the matrices
        use_numpy: If True, use NumPy's optimized multiplication
    
    Returns:
        Time taken in seconds
    """
    if use_numpy:
        # Use NumPy for faster computation
        A = np.random.rand(n, n)
        B = np.random.rand(n, n)
        
        start_time = time.time()
        C = np.dot(A, B)
        end_time = time.time()
    else:
        # Use naive implementation
        A = generate_random_matrix(n)
        B = generate_random_matrix(n)
        
        start_time = time.time()
        C = matrix_multiply_naive(A, B)
        end_time = time.time()
    
    return end_time - start_time


def main():
    print("=" * 80)
    print("Exercise 1.5: N × N Matrix Multiplication Performance Analysis")
    print("=" * 80)
    
    # Parameters
    max_n = 1000
    step = 10
    
    # For naive implementation, we'll use smaller N to avoid excessive runtime
    # For NumPy, we can go up to 1000
    
    print("\nNote: Naive implementation is O(n^3) and very slow for large N.")
    print("We'll test naive implementation up to N=100 and NumPy up to N=1000.\n")
    
    # Test naive implementation (smaller range)
    print("Testing naive implementation (N = 10 to 100, step = 10)...")
    print("-" * 80)
    
    n_values_naive = list(range(10, 101, 10))
    times_naive = []
    
    for n in n_values_naive:
        elapsed = measure_multiplication_time(n, use_numpy=False)
        times_naive.append(elapsed)
        print(f"N = {n:4d}, Time = {elapsed:8.6f} seconds")
    
    # Test NumPy implementation (full range)
    print("\nTesting NumPy implementation (N = 10 to 1000, step = 10)...")
    print("-" * 80)
    
    n_values_numpy = list(range(10, max_n + 1, step))
    times_numpy = []
    
    for n in n_values_numpy:
        elapsed = measure_multiplication_time(n, use_numpy=True)
        times_numpy.append(elapsed)
        if n % 100 == 0 or n <= 100:
            print(f"N = {n:4d}, Time = {elapsed:8.6f} seconds")
    
    # Plotting
    print("\nGenerating plots...")
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Matrix Multiplication Performance Analysis', fontsize=16, fontweight='bold')
    
    # Plot 1: Naive implementation
    axes[0, 0].plot(n_values_naive, times_naive, 'b-o', linewidth=2, markersize=6)
    axes[0, 0].set_xlabel('Matrix Size (N)', fontsize=11)
    axes[0, 0].set_ylabel('Time (seconds)', fontsize=11)
    axes[0, 0].set_title('Naive Implementation (O(n³))', fontsize=12, fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: NumPy implementation
    axes[0, 1].plot(n_values_numpy, times_numpy, 'r-o', linewidth=2, markersize=4)
    axes[0, 1].set_xlabel('Matrix Size (N)', fontsize=11)
    axes[0, 1].set_ylabel('Time (seconds)', fontsize=11)
    axes[0, 1].set_title('NumPy Implementation (Optimized)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Comparison (log scale)
    axes[1, 0].plot(n_values_naive, times_naive, 'b-o', label='Naive', linewidth=2, markersize=6)
    axes[1, 0].plot(n_values_numpy[:len(n_values_naive)], times_numpy[:len(n_values_naive)], 
                    'r-s', label='NumPy', linewidth=2, markersize=6)
    axes[1, 0].set_xlabel('Matrix Size (N)', fontsize=11)
    axes[1, 0].set_ylabel('Time (seconds, log scale)', fontsize=11)
    axes[1, 0].set_title('Comparison (N = 10 to 100)', fontsize=12, fontweight='bold')
    axes[1, 0].set_yscale('log')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: NumPy full range
    axes[1, 1].plot(n_values_numpy, times_numpy, 'g-o', linewidth=2, markersize=3)
    axes[1, 1].set_xlabel('Matrix Size (N)', fontsize=11)
    axes[1, 1].set_ylabel('Time (seconds)', fontsize=11)
    axes[1, 1].set_title('NumPy Full Range (N = 10 to 1000)', fontsize=12, fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Save the plot
    output_file = 'exercise_1_5_results.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Plot saved as '{output_file}'")
    
    plt.show()
    
    print("\n" + "=" * 80)
    print("Analysis Complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()

