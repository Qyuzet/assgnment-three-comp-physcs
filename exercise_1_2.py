"""
Exercise 1.2: Write a program to convert any number (base 10) to binary format
"""

def decimal_to_binary(num, precision=17):
    """
    Convert a decimal number (base 10) to binary format.
    
    Args:
        num: The decimal number to convert (can be integer or float)
        precision: Number of digits after the decimal point for fractional part
    
    Returns:
        String representation of the binary number
    """
    if num == 0:
        return "0"
    
    # Handle negative numbers
    if num < 0:
        sign = '-'
        num = abs(num)
    else:
        sign = ''
    
    # Separate integer and fractional parts
    integer_part = int(num)
    fractional_part = num - integer_part
    
    # Convert integer part to binary
    if integer_part == 0:
        binary_integer = '0'
    else:
        binary_integer = ''
        temp = integer_part
        while temp > 0:
            binary_integer = str(temp % 2) + binary_integer
            temp //= 2
    
    # Convert fractional part to binary
    binary_fractional = ''
    if fractional_part > 0:
        count = 0
        seen_values = set()
        while fractional_part > 0 and count < precision:
            # Check for repeating pattern
            if fractional_part in seen_values:
                break
            seen_values.add(fractional_part)
            
            fractional_part *= 2
            bit = int(fractional_part)
            binary_fractional += str(bit)
            fractional_part -= bit
            count += 1
    
    # Combine parts
    if binary_fractional:
        return f"{sign}{binary_integer}.{binary_fractional}"
    else:
        return f"{sign}{binary_integer}"


def main():
    print("=" * 70)
    print("Exercise 1.2: Decimal to Binary Converter")
    print("=" * 70)
    print("\nThis program converts any decimal number to binary format.")
    print("Fractional parts are computed up to 17 digits after the decimal point.\n")
    
    # Test cases
    test_numbers = [
        20.25,
        0.3,
        0.1,
        42,
        -15.5,
        100.125,
        0.5,
        0.75,
        1025.625,
        255.255
    ]
    
    print("Test conversions:")
    print("-" * 70)
    for num in test_numbers:
        binary = decimal_to_binary(num)
        print(f"{num:>10} (decimal) = {binary} (binary)")
    
    # Interactive mode
    print("\n" + "=" * 70)
    print("Interactive Mode")
    print("=" * 70)
    print("Enter decimal numbers to convert (or 'q' to quit):\n")
    
    while True:
        try:
            user_input = input("Enter a number: ").strip()
            if user_input.lower() == 'q':
                print("Exiting...")
                break
            
            num = float(user_input)
            binary = decimal_to_binary(num)
            print(f"Binary: {binary}\n")
            
        except ValueError:
            print("Invalid input. Please enter a valid number or 'q' to quit.\n")
        except KeyboardInterrupt:
            print("\nExiting...")
            break


if __name__ == "__main__":
    main()

