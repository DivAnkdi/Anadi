#!/usr/bin/env python3
"""
Simple example showing how to use the Roman numeral converter.
"""

from roman_numerals import Solution

def main():
    # Create an instance of the solution
    converter = Solution()
    
    # Example conversions
    numbers = [1, 4, 9, 58, 1994, 3999]
    
    print("Roman Numeral Converter - Usage Example")
    print("=" * 40)
    
    for num in numbers:
        roman = converter.intToRoman(num)
        print(f"{num:4d} -> {roman}")
    
    print("\n" + "=" * 40)
    print("You can also use it in your own code:")
    print("""
from roman_numerals import Solution

converter = Solution()
result = converter.intToRoman(1994)  # Returns "MCMXCIV"
print(result)
    """)

if __name__ == "__main__":
    main()