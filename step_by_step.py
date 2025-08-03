#!/usr/bin/env python3
"""
Step-by-step demonstration of Roman numeral conversion.
"""

def show_conversion_steps(num):
    """Show the step-by-step conversion process."""
    print(f"\nConverting {num} to Roman numeral:")
    print("=" * 50)
    
    # Define symbols in order (same as in the solution)
    roman_symbols = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I")
    ]
    
    result = ""
    remaining = num
    step = 1
    
    print(f"Starting value: {remaining}")
    print("-" * 40)
    
    for value, symbol in roman_symbols:
        if remaining >= value:
            count = remaining // value
            result += symbol * count
            remaining -= value * count
            
            print(f"Step {step}: {value} = {symbol} × {count}")
            print(f"  Remaining: {remaining}")
            print(f"  Result: '{result}'")
            print()
            step += 1
    
    print(f"Final result: {result}")
    return result

def main():
    print("Roman Numeral Conversion - Step by Step Demo")
    print("=" * 50)
    
    # Example conversions
    examples = [4, 9, 58, 1994]
    
    for num in examples:
        show_conversion_steps(num)
        print("\n" + "="*50)

if __name__ == "__main__":
    main()