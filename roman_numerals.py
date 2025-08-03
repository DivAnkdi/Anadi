class Solution:
    def intToRoman(self, num: int) -> str:
        """
        Convert an integer to a Roman numeral.
        
        Args:
            num: An integer between 1 and 3999
            
        Returns:
            A string representing the Roman numeral
        """
        # Define the Roman numeral symbols and their values
        # Ordered from largest to smallest for efficient processing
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
        
        # Process each symbol from largest to smallest
        for value, symbol in roman_symbols:
            # While the current value can be subtracted from num
            while num >= value:
                result += symbol
                num -= value
                
        return result


# Test cases to verify the solution
def test_roman_conversion():
    solution = Solution()
    
    test_cases = [
        (1, "I"),
        (3, "III"),
        (4, "IV"),
        (5, "V"),
        (9, "IX"),
        (10, "X"),
        (40, "XL"),
        (50, "L"),
        (90, "XC"),
        (100, "C"),
        (400, "CD"),
        (500, "D"),
        (900, "CM"),
        (1000, "M"),
        (58, "LVIII"),
        (1994, "MCMXCIV"),
        (3999, "MMMCMXCIX")
    ]
    
    print("Testing Roman numeral conversion:")
    print("-" * 40)
    
    for num, expected in test_cases:
        result = solution.intToRoman(num)
        status = "✓" if result == expected else "✗"
        print(f"{status} {num:4d} -> {result:8s} (expected: {expected})")
    
    print("-" * 40)


if __name__ == "__main__":
    test_roman_conversion()