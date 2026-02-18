"""
Run all exercises sequentially with user prompts.
This script allows you to run all exercises or select specific ones.
"""

import subprocess
import sys
import os


def run_exercise(exercise_num, filename, description):
    """Run a single exercise."""
    print("\n" + "=" * 80)
    print(f"Exercise {exercise_num}: {description}")
    print("=" * 80)
    
    response = input(f"\nRun Exercise {exercise_num}? (y/n/q to quit): ").strip().lower()
    
    if response == 'q':
        return False
    elif response == 'y':
        print(f"\nRunning {filename}...\n")
        try:
            result = subprocess.run([sys.executable, filename], 
                                   capture_output=False, 
                                   text=True)
            if result.returncode != 0:
                print(f"\nWarning: Exercise {exercise_num} exited with code {result.returncode}")
        except Exception as e:
            print(f"\nError running {filename}: {e}")
        
        input("\nPress Enter to continue...")
    else:
        print(f"Skipping Exercise {exercise_num}...")
    
    return True


def main():
    print("=" * 80)
    print("Computational Physics - Week 3: All Exercises")
    print("=" * 80)
    print("\nThis script will run all exercises sequentially.")
    print("You can choose to run each exercise or skip it.")
    print("Some exercises (1.4 and 1.5) may take several minutes to complete.")
    
    exercises = [
        (1.1, "exercise_1_1.py", "Decimal to Binary Conversion"),
        (1.2, "exercise_1_2.py", "Decimal to Binary Converter Program"),
        (1.3, "exercise_1_3.py", "Floating Point Representation"),
        (1.4, "exercise_1_4.py", "Selection Sort Performance (may take several minutes)"),
        (1.5, "exercise_1_5.py", "Matrix Multiplication Performance"),
        (1.6, "exercise_1_6.py", "Numerical Integration"),
    ]
    
    for num, filename, description in exercises:
        if not os.path.exists(filename):
            print(f"\nWarning: {filename} not found. Skipping...")
            continue
        
        continue_running = run_exercise(num, filename, description)
        if not continue_running:
            print("\nExiting...")
            break
    
    print("\n" + "=" * 80)
    print("All selected exercises completed!")
    print("=" * 80)
    print("\nGenerated files:")
    print("  - exercise_1_5_results.png (if Exercise 1.5 was run)")
    print("\nFor detailed solutions, see SOLUTIONS.md")
    print("For usage instructions, see README.md")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Exiting...")
        sys.exit(0)

