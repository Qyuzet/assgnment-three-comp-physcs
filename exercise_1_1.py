"""
Exercise 1.1: Convert decimal numbers to binary format
Convert the following to binary (up to 17 digits after decimal point):
1. 20.25
2. 0.3
3. 0.1 + 0.1 + 0.1 (convert and add separately)
"""

def decimal_to_binary(num, precision=17):
    """
    Convert a decimal number to binary format.
    
    Args:
        num: The decimal number to convert
        precision: Number of digits after the decimal point
    
    Returns:
        String representation of the binary number
    """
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
        binary_integer = bin(integer_part)[2:]  # Remove '0b' prefix
    
    # Convert fractional part to binary
    binary_fractional = ''
    count = 0
    while fractional_part > 0 and count < precision:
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
    print("Exercise 1.1: Decimal to Binary Conversion")
    print("=" * 70)
    
    # 1. Convert 20.25
    num1 = 20.25
    binary1 = decimal_to_binary(num1)
    print(f"\n1. {num1} in binary:")
    print(f"   {binary1}")
    
    # 2. Convert 0.3
    num2 = 0.3
    binary2 = decimal_to_binary(num2)
    print(f"\n2. {num2} in binary:")
    print(f"   {binary2}")
    
    # 3. Convert 0.1 + 0.1 + 0.1 (convert and add separately)
    num3a = 0.1
    num3b = 0.1
    num3c = 0.1
    binary3a = decimal_to_binary(num3a)
    binary3b = decimal_to_binary(num3b)
    binary3c = decimal_to_binary(num3c)
    
    # Also show the sum
    sum_result = num3a + num3b + num3c
    binary_sum = decimal_to_binary(sum_result)
    
    print(f"\n3. 0.1 + 0.1 + 0.1 (convert separately):")
    print(f"   0.1 in binary: {binary3a}")
    print(f"   0.1 in binary: {binary3b}")
    print(f"   0.1 in binary: {binary3c}")
    print(f"   Sum (0.1 + 0.1 + 0.1 = {sum_result}) in binary: {binary_sum}")
    
    # Additional verification
    print("\n" + "=" * 70)
    print("Verification:")
    print("=" * 70)
    print(f"20.25 = 16 + 4 + 0.25 = 2^4 + 2^2 + 2^(-2)")
    print(f"Expected: 10100.01")
    print(f"Got:      {binary1}")
    print(f"Match: {binary1 == '10100.01'}")
    
    print(f"\n0.3 is a repeating binary fraction")
    print(f"Got: {binary2}")
    
    print(f"\n0.1 is also a repeating binary fraction")
    print(f"Got: {binary3a}")


if __name__ == "__main__":
    main()

