# Roman Numeral Converter

This project implements an algorithm to convert integers to Roman numerals following the standard rules.

## Algorithm Explanation

The solution uses a **greedy approach** with the following key principles:

### Roman Numeral Rules:
1. **Symbols and Values:**
   - I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000

2. **Subtractive Notation:**
   - 4 = IV (5-1), 9 = IX (10-1)
   - 40 = XL (50-10), 90 = XC (100-10)
   - 400 = CD (500-100), 900 = CM (1000-100)

3. **Repetition Rules:**
   - Only I, X, C, M can be repeated (max 3 times)
   - V, L, D cannot be repeated

### Implementation Strategy:
The algorithm processes symbols from largest to smallest value:

1. **Ordered Symbol List:** Pre-defined list of (value, symbol) pairs ordered from largest to smallest
2. **Greedy Selection:** For each symbol, repeatedly subtract its value while possible
3. **Automatic Subtractive Forms:** The ordered list includes subtractive forms (CM, CD, XC, XL, IX, IV) which are processed before their component parts

### Time Complexity: O(1)
Since Roman numerals have a maximum value (3999), the algorithm has constant time complexity.

### Space Complexity: O(1)
The symbol list is fixed size, and output is bounded by the maximum Roman numeral length.

## Usage

```python
from roman_numerals import Solution

solution = Solution()
result = solution.intToRoman(1994)  # Returns "MCMXCIV"
```

## Test Cases

The solution includes comprehensive test cases covering:
- Basic symbols (I, V, X, L, C, D, M)
- Subtractive forms (IV, IX, XL, XC, CD, CM)
- Complex numbers (1994, 3999)
- Edge cases (1, 3, 58)

Run the tests with:
```bash
python3 roman_numerals.py
```

## Example Conversions

| Integer | Roman Numeral | Explanation |
|---------|---------------|-------------|
| 1 | I | Basic symbol |
| 3 | III | Repetition of I (max 3) |
| 4 | IV | Subtractive form (5-1) |
| 9 | IX | Subtractive form (10-1) |
| 58 | LVIII | L(50) + V(5) + III(3) |
| 1994 | MCMXCIV | M(1000) + CM(900) + XC(90) + IV(4) |
| 3999 | MMMCMXCIX | MMM(3000) + CM(900) + XC(90) + IX(9) |