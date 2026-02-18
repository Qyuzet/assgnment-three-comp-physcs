"""
Exercise 1.3: Represent the number 1025.625 using:
1. Single precision (32-bit IEEE 754)
2. Double precision (64-bit IEEE 754)
"""

import struct


def float_to_binary_representation(num, precision='single'):
    """
    Convert a number to its IEEE 754 binary representation.
    
    Args:
        num: The number to convert
        precision: 'single' for 32-bit or 'double' for 64-bit
    
    Returns:
        Dictionary with sign, exponent, mantissa, and full binary representation
    """
    if precision == 'single':
        # Pack as single precision (32-bit)
        packed = struct.pack('!f', num)
        bits = 32
        exp_bits = 8
        mantissa_bits = 23
        bias = 127
    else:  # double
        # Pack as double precision (64-bit)
        packed = struct.pack('!d', num)
        bits = 64
        exp_bits = 11
        mantissa_bits = 52
        bias = 1023
    
    # Convert to binary string
    binary = ''.join(f'{byte:08b}' for byte in packed)
    
    # Extract components
    sign = binary[0]
    exponent = binary[1:1+exp_bits]
    mantissa = binary[1+exp_bits:]
    
    # Convert exponent to decimal
    exp_decimal = int(exponent, 2)
    actual_exponent = exp_decimal - bias
    
    return {
        'binary': binary,
        'sign': sign,
        'exponent': exponent,
        'mantissa': mantissa,
        'exponent_decimal': exp_decimal,
        'actual_exponent': actual_exponent,
        'bias': bias
    }


def decimal_to_binary(num, precision=17):
    """Convert decimal to binary string representation."""
    if num < 0:
        sign = '-'
        num = abs(num)
    else:
        sign = ''
    
    integer_part = int(num)
    fractional_part = num - integer_part
    
    # Integer part
    if integer_part == 0:
        binary_integer = '0'
    else:
        binary_integer = bin(integer_part)[2:]
    
    # Fractional part
    binary_fractional = ''
    count = 0
    while fractional_part > 0 and count < precision:
        fractional_part *= 2
        bit = int(fractional_part)
        binary_fractional += str(bit)
        fractional_part -= bit
        count += 1
    
    if binary_fractional:
        return f"{sign}{binary_integer}.{binary_fractional}"
    else:
        return f"{sign}{binary_integer}"


def main():
    num = 1025.625
    
    print("=" * 80)
    print(f"Exercise 1.3: Representing {num} in IEEE 754 Format")
    print("=" * 80)
    
    # First, show the binary representation
    binary_rep = decimal_to_binary(num)
    print(f"\nDecimal: {num}")
    print(f"Binary:  {binary_rep}")
    
    # Breakdown
    print(f"\nBreakdown:")
    print(f"  1025 = 1024 + 1 = 2^10 + 2^0 = 10000000001 (binary)")
    print(f"  0.625 = 0.5 + 0.125 = 2^(-1) + 2^(-3) = 0.101 (binary)")
    print(f"  Combined: 10000000001.101")
    
    # Single precision
    print("\n" + "=" * 80)
    print("1. SINGLE PRECISION (32-bit IEEE 754)")
    print("=" * 80)
    
    single = float_to_binary_representation(num, 'single')
    
    print(f"\nFull binary representation (32 bits):")
    print(f"  {single['binary']}")
    print(f"\nComponents:")
    print(f"  Sign bit (1 bit):       {single['sign']} ({'positive' if single['sign'] == '0' else 'negative'})")
    print(f"  Exponent (8 bits):      {single['exponent']} (decimal: {single['exponent_decimal']}, actual: {single['actual_exponent']})")
    print(f"  Mantissa (23 bits):     {single['mantissa']}")
    print(f"\nFormat breakdown:")
    print(f"  [{single['sign']}] [{single['exponent']}] [{single['mantissa']}]")
    print(f"   ^         ^                    ^")
    print(f"  sign   exponent            mantissa")
    print(f"\nNormalized form: (-1)^{single['sign']} × 1.{single['mantissa']} × 2^{single['actual_exponent']}")
    
    # Double precision
    print("\n" + "=" * 80)
    print("2. DOUBLE PRECISION (64-bit IEEE 754)")
    print("=" * 80)
    
    double = float_to_binary_representation(num, 'double')
    
    print(f"\nFull binary representation (64 bits):")
    print(f"  {double['binary']}")
    print(f"\nComponents:")
    print(f"  Sign bit (1 bit):       {double['sign']} ({'positive' if double['sign'] == '0' else 'negative'})")
    print(f"  Exponent (11 bits):     {double['exponent']} (decimal: {double['exponent_decimal']}, actual: {double['actual_exponent']})")
    print(f"  Mantissa (52 bits):     {double['mantissa']}")
    print(f"\nFormat breakdown:")
    print(f"  [{double['sign']}] [{double['exponent']}] [{double['mantissa']}]")
    print(f"   ^         ^                                  ^")
    print(f"  sign   exponent                          mantissa")
    print(f"\nNormalized form: (-1)^{double['sign']} × 1.{double['mantissa']} × 2^{double['actual_exponent']}")
    
    # Verification
    print("\n" + "=" * 80)
    print("Verification:")
    print("=" * 80)
    single_val = struct.unpack('!f', struct.pack('!f', num))[0]
    double_val = struct.unpack('!d', struct.pack('!d', num))[0]
    print(f"Original value:        {num}")
    print(f"Single precision:      {single_val}")
    print(f"Double precision:      {double_val}")
    print(f"Single precision loss: {abs(num - single_val)}")
    print(f"Double precision loss: {abs(num - double_val)}")


if __name__ == "__main__":
    main()

