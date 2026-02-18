# Quick Start Guide

## Installation

1. Ensure Python 3.7 or higher is installed:
```bash
python --version
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Running Exercises

### Option 1: Run All Exercises Interactively
```bash
python run_all_exercises.py
```
This will prompt you for each exercise and allow you to run them selectively.

### Option 2: Run Individual Exercises

**Exercise 1.1 - Decimal to Binary Conversion:**
```bash
python exercise_1_1.py
```
Output: Shows binary representations of 20.25, 0.3, and 0.1

**Exercise 1.2 - Binary Converter Program:**
```bash
python exercise_1_2.py
```
Output: Test cases + interactive mode for custom conversions

**Exercise 1.3 - Floating Point Representation:**
```bash
python exercise_1_3.py
```
Output: IEEE 754 representation of 1025.625 in single and double precision

**Exercise 1.4 - Selection Sort Performance:**
```bash
python exercise_1_4.py
```
Output: Finds minimum N for 1-minute runtime (may take several minutes)

**Exercise 1.5 - Matrix Multiplication:**
```bash
python exercise_1_5.py
```
Output: Performance data + generates `exercise_1_5_results.png`

**Exercise 1.6 - Numerical Integration:**
```bash
python exercise_1_6.py
```
Output: High-precision integration examples + interactive mode

## Quick Test

To verify everything is working:
```bash
python exercise_1_1.py
```

Expected output should show:
- 20.25 = 10100.01 in binary
- 0.3 = 0.01001100110011001 in binary
- 0.1 = 0.00011001100110011 in binary

## File Structure

```
.
├── task.md                    # Original assignment
├── README.md                  # Detailed documentation
├── SOLUTIONS.md               # Complete solutions with explanations
├── QUICK_START.md            # This file
├── requirements.txt           # Python dependencies
├── run_all_exercises.py      # Run all exercises interactively
├── exercise_1_1.py           # Exercise 1.1 solution
├── exercise_1_2.py           # Exercise 1.2 solution
├── exercise_1_3.py           # Exercise 1.3 solution
├── exercise_1_4.py           # Exercise 1.4 solution
├── exercise_1_5.py           # Exercise 1.5 solution
└── exercise_1_6.py           # Exercise 1.6 solution
```

## Expected Outputs

### Exercise 1.1
- Console output with binary conversions
- Verification of results

### Exercise 1.2
- Test conversions for multiple numbers
- Interactive mode for custom inputs

### Exercise 1.3
- Binary representation of 1025.625
- IEEE 754 single precision (32-bit) breakdown
- IEEE 754 double precision (64-bit) breakdown
- Verification of precision

### Exercise 1.4
- Performance measurements for various array sizes
- Minimum N value for 1-minute runtime
- Typical result: N ≈ 50,000 to 100,000 (system-dependent)

### Exercise 1.5
- Timing data for matrix sizes 10 to 1000
- PNG file with 4 performance plots:
  - Naive implementation
  - NumPy implementation
  - Comparison (log scale)
  - Full range analysis

### Exercise 1.6
- Example integrations with 1e-10 precision
- Comparison of methods
- Interactive mode for custom functions

## Time Estimates

- Exercise 1.1: < 1 second
- Exercise 1.2: < 1 second (+ interactive time)
- Exercise 1.3: < 1 second
- Exercise 1.4: 5-15 minutes (searches for 1-minute threshold)
- Exercise 1.5: 2-5 minutes (tests up to 1000x1000 matrices)
- Exercise 1.6: < 1 second (+ interactive time)

## Troubleshooting

**Import errors:**
```bash
pip install --upgrade numpy scipy matplotlib
```

**Exercise 1.4 takes too long:**
- The program is designed to find when runtime exceeds 60 seconds
- This is expected behavior
- You can modify the code to test smaller ranges if needed

**Exercise 1.5 plot doesn't show:**
- Check if `exercise_1_5_results.png` was created
- The plot window may be behind other windows
- The file is saved even if the window doesn't display

**Exercise 1.6 custom integration:**
- Use NumPy syntax: `np.sin(x)`, `np.exp(x)`, etc.
- Example: `np.sin(x) * np.exp(-x)`

## Next Steps

1. Run all exercises to verify solutions
2. Review SOLUTIONS.md for detailed explanations
3. Modify Exercise 1.6 for your specific textbook problem
4. Analyze the performance plots from Exercise 1.5
5. Compare your Exercise 1.4 results with classmates

## Support

For detailed explanations of each solution, see SOLUTIONS.md
For implementation details, see README.md

