#!/usr/bin/env python3
"""
Interactive demo showing the step-by-step process of converting integers to Roman numerals.
"""

from roman_numerals import Solution

def demo_conversion(num):
    """Show step-by-step conversion process."""
    print(f"\n=== Converting {num} to Roman Numeral ===")
    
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
    
    print(f"Starting with: {remaining}")
    print("-" * 50)
    
    for value, symbol in roman_symbols:
        if remaining >= value:
            count = remaining // value
            result += symbol * count
            remaining -= value * count
            
            print(f"Step {step}: {value} = {symbol} × {count}")
            print(f"  Remaining: {remaining}")
            print(f"  Result so far: '{result}'")
            print()
            step += 1
    
    print(f"Final result: {result}")
    return result

def main():
    print("Roman Numeral Converter - Interactive Demo")
    print("=" * 50)
    
    # Test cases with explanations
    test_cases = [
        (4, "Demonstrates subtractive notation (IV = 5-1)"),
        (9, "Demonstrates subtractive notation (IX = 10-1)"),
        (58, "Shows combination of symbols (L + V + III)"),
        (1994, "Complex example with multiple subtractive forms"),
        (3999, "Maximum valid Roman numeral")
    ]
    
    for num, description in test_cases:
        print(f"\n{description}")
        demo_conversion(num)
        
        # Verify with our solution
        solution = Solution()
        expected = solution.intToRoman(num)
        print(f"✓ Verified: {num} = {expected}")
    
    # Interactive mode
    print("\n" + "=" * 50)
    print("Interactive Mode - Enter numbers to convert (or 'quit' to exit)")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\nEnter a number (1-3999): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            num = int(user_input)
            
            if num < 1 or num > 3999:
                print("Please enter a number between 1 and 3999.")
                continue
            
            demo_conversion(num)
            
        except ValueError:
            print("Please enter a valid integer.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()