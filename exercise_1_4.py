"""
Exercise 1.4: Write a program that implements a Selection Sort to sort an array of size N.
Report the minimum N so that the program runs over 1 minute.
"""

import time
import random


def selection_sort(arr):
    """
    Implementation of Selection Sort algorithm.
    
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    
    Args:
        arr: List to be sorted
    
    Returns:
        Sorted list
    """
    n = len(arr)
    
    for i in range(n - 1):
        # Find the minimum element in the remaining unsorted array
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap the found minimum element with the first element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr


def measure_sort_time(n):
    """
    Measure the time taken to sort an array of size n using selection sort.
    
    Args:
        n: Size of the array
    
    Returns:
        Time taken in seconds
    """
    # Generate random array
    arr = [random.randint(1, 10000) for _ in range(n)]
    
    # Measure sorting time
    start_time = time.time()
    selection_sort(arr)
    end_time = time.time()
    
    return end_time - start_time


def find_minimum_n_for_one_minute():
    """
    Find the minimum N such that selection sort takes over 1 minute.
    """
    print("=" * 80)
    print("Exercise 1.4: Selection Sort - Finding Minimum N for 1 Minute Runtime")
    print("=" * 80)
    
    print("\nTesting different array sizes to find when runtime exceeds 60 seconds...")
    print("-" * 80)
    print(f"{'N':>10} | {'Time (seconds)':>20} | {'Status':>15}")
    print("-" * 80)
    
    # Start with smaller values and increase
    test_sizes = [1000, 5000, 10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000, 100000]
    
    target_time = 60.0  # 1 minute
    min_n = None
    
    for n in test_sizes:
        elapsed_time = measure_sort_time(n)
        status = "< 1 min" if elapsed_time < target_time else "> 1 min"
        
        print(f"{n:>10} | {elapsed_time:>20.4f} | {status:>15}")
        
        if elapsed_time > target_time and min_n is None:
            min_n = n
            print("-" * 80)
            print(f"\nMinimum N found: {min_n}")
            print(f"Time taken: {elapsed_time:.4f} seconds")
            break
    
    if min_n is None:
        print("\n" + "=" * 80)
        print("Note: None of the tested sizes exceeded 1 minute.")
        print("You may need to test larger values or the system is very fast.")
        print("=" * 80)
        
        # Try to estimate
        if len(test_sizes) > 1:
            last_n = test_sizes[-1]
            last_time = measure_sort_time(last_n)
            
            # Selection sort is O(n^2), so time ~ k * n^2
            # If we want time = 60, then n = sqrt(60/k) where k = time/n^2
            k = last_time / (last_n ** 2)
            estimated_n = int((target_time / k) ** 0.5)
            
            print(f"\nEstimated N for 60 seconds: ~{estimated_n}")
            print(f"Testing estimated value...")
            
            estimated_time = measure_sort_time(estimated_n)
            print(f"N = {estimated_n}, Time = {estimated_time:.4f} seconds")
            
            if estimated_time > target_time:
                min_n = estimated_n
    
    return min_n


def main():
    # First, demonstrate selection sort with a small example
    print("\nDemonstration with small array:")
    print("-" * 80)
    small_arr = [64, 25, 12, 22, 11]
    print(f"Original array: {small_arr}")
    sorted_arr = selection_sort(small_arr.copy())
    print(f"Sorted array:   {sorted_arr}")
    
    print("\n" + "=" * 80)
    print("Performance Testing")
    print("=" * 80)
    
    # Test with progressively larger arrays
    print("\nQuick performance test with smaller sizes:")
    print("-" * 80)
    print(f"{'N':>10} | {'Time (seconds)':>20}")
    print("-" * 80)
    
    for n in [100, 500, 1000, 2000, 5000]:
        elapsed = measure_sort_time(n)
        print(f"{n:>10} | {elapsed:>20.6f}")
    
    print("\n" + "=" * 80)
    
    # Find minimum N for 1 minute
    print("\nSearching for minimum N where runtime > 60 seconds...")
    print("(This may take several minutes...)\n")
    
    min_n = find_minimum_n_for_one_minute()
    
    if min_n:
        print("\n" + "=" * 80)
        print("RESULT")
        print("=" * 80)
        print(f"Minimum N for runtime > 1 minute: {min_n}")
        print("=" * 80)


if __name__ == "__main__":
    main()

