# Computational Physics - Week 3: Accuracy and Speed

This repository contains solutions to all exercises from Week 3 of the Computational Physics course (SCIE6063001).

## Exercises Overview

### Exercise 1.1: Decimal to Binary Conversion
Convert decimal numbers to binary format (up to 17 digits after decimal point):
- 20.25
- 0.3
- 0.1 + 0.1 + 0.1

**File:** `exercise_1_1.py`

**Run:**
```bash
python exercise_1_1.py
```

### Exercise 1.2: Decimal to Binary Converter Program
A general-purpose program to convert any decimal number to binary format.

**File:** `exercise_1_2.py`

**Run:**
```bash
python exercise_1_2.py
```

### Exercise 1.3: Floating Point Representation
Represent the number 1025.625 using:
- Single precision (32-bit IEEE 754)
- Double precision (64-bit IEEE 754)

**File:** `exercise_1_3.py`

**Run:**
```bash
python exercise_1_3.py
```

### Exercise 1.4: Selection Sort Performance
Implementation of Selection Sort algorithm to find the minimum array size N that takes over 1 minute to sort.

**File:** `exercise_1_4.py`

**Run:**
```bash
python exercise_1_4.py
```

**Note:** This program may take several minutes to complete as it searches for the threshold.

### Exercise 1.5: Matrix Multiplication Performance
N × N matrix multiplication with performance analysis:
- Tests matrix sizes from 10 to 1000 (step size = 10)
- Compares naive implementation vs NumPy optimized implementation
- Generates performance plots

**File:** `exercise_1_5.py`

**Run:**
```bash
python exercise_1_5.py
```

**Output:** Generates `exercise_1_5_results.png` with performance plots.

### Exercise 1.6: Numerical Integration
High-precision numerical integration using adaptive Simpson's rule and SciPy's quad function.
Calculates integrals with precision up to 1e-10.

**File:** `exercise_1_6.py`

**Run:**
```bash
python exercise_1_6.py
```

**Note:** Includes example problems and allows custom function integration.

## Requirements

- Python 3.7 or higher
- NumPy
- SciPy
- Matplotlib

Install dependencies:
```bash
pip install -r requirements.txt
```

## Running All Exercises

To run all exercises sequentially:

```bash
python exercise_1_1.py
python exercise_1_2.py
python exercise_1_3.py
python exercise_1_4.py
python exercise_1_5.py
python exercise_1_6.py
```

## Results Summary

### Exercise 1.1 Results
- 20.25 in binary: `10100.01`
- 0.3 in binary: `0.01001100110011001` (repeating)
- 0.1 in binary: `0.00011001100110011` (repeating)

### Exercise 1.3 Results
1025.625 in binary: `10000000001.101`

**Single Precision (32-bit):**
- Sign: 0 (positive)
- Exponent: 8 bits
- Mantissa: 23 bits

**Double Precision (64-bit):**
- Sign: 0 (positive)
- Exponent: 11 bits
- Mantissa: 52 bits

### Exercise 1.4 Results
The minimum N for Selection Sort to run over 1 minute depends on your system's performance.
Typical values range from 50,000 to 100,000 elements.

### Exercise 1.5 Results
Matrix multiplication shows O(n³) complexity for naive implementation.
NumPy's optimized implementation is significantly faster due to:
- Optimized BLAS/LAPACK libraries
- Cache-friendly memory access patterns
- Vectorization

## Notes

- Exercise 1.2 includes an interactive mode for testing custom decimal numbers
- Exercise 1.4 runtime depends on system performance
- Exercise 1.5 generates visualization plots saved as PNG files
- Exercise 1.6 requires the specific problem from the textbook (Exercise 4.4, page 138)

## Author

Computational Physics Assignment - Week 3

## License

Educational use only.

