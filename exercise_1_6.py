"""
Exercise 1.6: Calculate the integral with precision up to 1e-10
(Exercise 4.4 on page 138 of the textbook)

Note: Without access to the specific textbook, this implements common numerical
integration methods with high precision. Common Exercise 4.4 problems include:
- Integrating functions like sin(x), exp(x), polynomials
- Definite integrals over specific ranges

This implementation uses adaptive Simpson's rule for high precision.
"""

import numpy as np
from scipy import integrate
import math


def adaptive_simpsons(f, a, b, epsilon=1e-10, max_recursion=50):
    """
    Adaptive Simpson's rule for numerical integration with high precision.
    
    Args:
        f: Function to integrate
        a: Lower bound
        b: Upper bound
        epsilon: Desired precision
        max_recursion: Maximum recursion depth
    
    Returns:
        Approximate integral value
    """
    def simpsons_rule(f, a, b):
        """Basic Simpson's rule for interval [a, b]."""
        c = (a + b) / 2.0
        h = (b - a) / 2.0
        return h / 3.0 * (f(a) + 4.0 * f(c) + f(b))
    
    def recursive_simpsons(f, a, b, epsilon, whole, depth):
        """Recursive adaptive Simpson's rule."""
        if depth > max_recursion:
            return whole
        
        c = (a + b) / 2.0
        left = simpsons_rule(f, a, c)
        right = simpsons_rule(f, c, b)
        
        if abs(left + right - whole) <= 15 * epsilon:
            return left + right + (left + right - whole) / 15.0
        
        return (recursive_simpsons(f, a, c, epsilon/2.0, left, depth+1) +
                recursive_simpsons(f, c, b, epsilon/2.0, right, depth+1))
    
    whole = simpsons_rule(f, a, b)
    return recursive_simpsons(f, a, b, epsilon, whole, 0)


def example_problem_1():
    """
    Example: Integrate sin(x) from 0 to pi
    Exact answer: 2
    """
    print("\nExample Problem 1: ∫₀^π sin(x) dx")
    print("-" * 80)
    
    f = lambda x: np.sin(x)
    a, b = 0, np.pi
    exact = 2.0
    
    # Using adaptive Simpson's
    result_adaptive = adaptive_simpsons(f, a, b, epsilon=1e-10)
    
    # Using scipy for comparison
    result_scipy, error_scipy = integrate.quad(f, a, b, epsabs=1e-10)
    
    print(f"Exact value:              {exact}")
    print(f"Adaptive Simpson's:       {result_adaptive:.15f}")
    print(f"Error (Adaptive):         {abs(result_adaptive - exact):.2e}")
    print(f"SciPy quad:               {result_scipy:.15f}")
    print(f"Error (SciPy):            {abs(result_scipy - exact):.2e}")
    print(f"Estimated error (SciPy):  {error_scipy:.2e}")


def example_problem_2():
    """
    Example: Integrate exp(-x^2) from 0 to 1
    This is related to the error function
    """
    print("\nExample Problem 2: ∫₀¹ exp(-x²) dx")
    print("-" * 80)
    
    f = lambda x: np.exp(-x**2)
    a, b = 0, 1
    
    # Using adaptive Simpson's
    result_adaptive = adaptive_simpsons(f, a, b, epsilon=1e-10)
    
    # Using scipy for comparison
    result_scipy, error_scipy = integrate.quad(f, a, b, epsabs=1e-10)
    
    # Exact value using error function
    exact = np.sqrt(np.pi) / 2 * math.erf(1)
    
    print(f"Exact value (erf):        {exact:.15f}")
    print(f"Adaptive Simpson's:       {result_adaptive:.15f}")
    print(f"Error (Adaptive):         {abs(result_adaptive - exact):.2e}")
    print(f"SciPy quad:               {result_scipy:.15f}")
    print(f"Error (SciPy):            {abs(result_scipy - exact):.2e}")
    print(f"Estimated error (SciPy):  {error_scipy:.2e}")


def example_problem_3():
    """
    Example: Integrate 1/(1+x^2) from 0 to 1
    Exact answer: pi/4
    """
    print("\nExample Problem 3: ∫₀¹ 1/(1+x²) dx")
    print("-" * 80)
    
    f = lambda x: 1.0 / (1.0 + x**2)
    a, b = 0, 1
    exact = np.pi / 4
    
    # Using adaptive Simpson's
    result_adaptive = adaptive_simpsons(f, a, b, epsilon=1e-10)
    
    # Using scipy for comparison
    result_scipy, error_scipy = integrate.quad(f, a, b, epsabs=1e-10)
    
    print(f"Exact value (π/4):        {exact:.15f}")
    print(f"Adaptive Simpson's:       {result_adaptive:.15f}")
    print(f"Error (Adaptive):         {abs(result_adaptive - exact):.2e}")
    print(f"SciPy quad:               {result_scipy:.15f}")
    print(f"Error (SciPy):            {abs(result_scipy - exact):.2e}")
    print(f"Estimated error (SciPy):  {error_scipy:.2e}")


def custom_integration():
    """
    Allow user to define custom integration problem.
    """
    print("\nCustom Integration Problem")
    print("-" * 80)
    print("Define your function and bounds.")
    print("Example functions: np.sin(x), np.exp(-x**2), 1/(1+x**2), x**2, etc.\n")
    
    try:
        func_str = input("Enter function f(x): ")
        f = lambda x: eval(func_str)
        
        a = float(input("Enter lower bound a: "))
        b = float(input("Enter upper bound b: "))
        
        print(f"\nIntegrating: ∫_{a}^{b} {func_str} dx")
        print(f"Precision: 1e-10\n")
        
        result_adaptive = adaptive_simpsons(f, a, b, epsilon=1e-10)
        result_scipy, error_scipy = integrate.quad(f, a, b, epsabs=1e-10)
        
        print(f"Adaptive Simpson's:       {result_adaptive:.15f}")
        print(f"SciPy quad:               {result_scipy:.15f}")
        print(f"Difference:               {abs(result_adaptive - result_scipy):.2e}")
        print(f"Estimated error (SciPy):  {error_scipy:.2e}")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    print("=" * 80)
    print("Exercise 1.6: Numerical Integration with Precision 1e-10")
    print("=" * 80)
    print("\nThis program demonstrates high-precision numerical integration")
    print("using adaptive Simpson's rule and SciPy's quad function.")
    
    # Run example problems
    example_problem_1()
    example_problem_2()
    example_problem_3()
    
    # Custom integration
    print("\n" + "=" * 80)
    custom_integration()
    
    print("\n" + "=" * 80)
    print("Note: Please refer to Exercise 4.4 on page 138 of your textbook")
    print("for the specific problem. Modify the function and bounds accordingly.")
    print("=" * 80)


if __name__ == "__main__":
    main()

