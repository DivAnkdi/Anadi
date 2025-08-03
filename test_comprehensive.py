#!/usr/bin/env python3
"""
Comprehensive test suite for Roman numeral conversion.
Tests all edge cases and rules.
"""

from roman_numerals import Solution

def test_all_cases():
    """Test comprehensive set of cases."""
    solution = Solution()
    
    # Test cases covering all rules
    test_cases = [
        # Basic symbols
        (1, "I"),
        (5, "V"),
        (10, "X"),
        (50, "L"),
        (100, "C"),
        (500, "D"),
        (1000, "M"),
        
        # Repetition rules (max 3 times for I, X, C, M)
        (2, "II"),
        (3, "III"),
        (20, "XX"),
        (30, "XXX"),
        (200, "CC"),
        (300, "CCC"),
        (2000, "MM"),
        (3000, "MMM"),
        
        # Subtractive notation
        (4, "IV"),
        (9, "IX"),
        (40, "XL"),
        (90, "XC"),
        (400, "CD"),
        (900, "CM"),
        
        # Complex combinations
        (6, "VI"),
        (7, "VII"),
        (8, "VIII"),
        (11, "XI"),
        (12, "XII"),
        (13, "XIII"),
        (14, "XIV"),
        (15, "XV"),
        (16, "XVI"),
        (17, "XVII"),
        (18, "XVIII"),
        (19, "XIX"),
        
        # Larger numbers
        (58, "LVIII"),
        (1994, "MCMXCIV"),
        (3999, "MMMCMXCIX"),
        
        # Edge cases
        (49, "XLIX"),
        (99, "XCIX"),
        (499, "CDXCIX"),
        (999, "CMXCIX"),
    ]
    
    print("Comprehensive Roman Numeral Test Suite")
    print("=" * 60)
    
    passed = 0
    failed = 0
    
    for num, expected in test_cases:
        result = solution.intToRoman(num)
        if result == expected:
            status = "✓ PASS"
            passed += 1
        else:
            status = "✗ FAIL"
            failed += 1
            
        print(f"{status} {num:4d} -> {result:12s} (expected: {expected})")
    
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} tests failed")
    
    return failed == 0

def test_algorithm_correctness():
    """Test that the algorithm follows all Roman numeral rules."""
    solution = Solution()
    
    print("\nTesting Algorithm Correctness:")
    print("-" * 40)
    
    # Test 1: No more than 3 consecutive I, X, C, M
    test_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    
    for num in test_numbers:
        result = solution.intToRoman(num)
        # Check for invalid patterns
        if "IIII" in result or "XXXX" in result or "CCCC" in result or "MMMM" in result:
            print(f"❌ Rule violation: {num} -> {result} (too many consecutive symbols)")
            return False
        if "VV" in result or "LL" in result or "DD" in result:
            print(f"❌ Rule violation: {num} -> {result} (V, L, D cannot be repeated)")
            return False
    
    print("✓ Repetition rules verified")
    
    # Test 2: Subtractive notation is used correctly
    subtractive_tests = [
        (4, "IV"), (9, "IX"),
        (40, "XL"), (90, "XC"),
        (400, "CD"), (900, "CM")
    ]
    
    for num, expected in subtractive_tests:
        result = solution.intToRoman(num)
        if result != expected:
            print(f"❌ Subtractive notation error: {num} -> {result} (expected {expected})")
            return False
    
    print("✓ Subtractive notation verified")
    
    # Test 3: Maximum valid Roman numeral
    max_result = solution.intToRoman(3999)
    if max_result != "MMMCMXCIX":
        print(f"❌ Maximum value error: 3999 -> {max_result}")
        return False
    
    print("✓ Maximum value verified")
    print("✓ All algorithm correctness tests passed!")
    return True

def main():
    """Run all tests."""
    print("Roman Numeral Converter - Comprehensive Test Suite")
    print("=" * 60)
    
    # Run basic tests
    basic_tests_passed = test_all_cases()
    
    # Run algorithm correctness tests
    correctness_passed = test_algorithm_correctness()
    
    print("\n" + "=" * 60)
    print("FINAL RESULTS:")
    print(f"Basic Tests: {'✓ PASSED' if basic_tests_passed else '❌ FAILED'}")
    print(f"Algorithm Correctness: {'✓ PASSED' if correctness_passed else '❌ FAILED'}")
    
    if basic_tests_passed and correctness_passed:
        print("\n🎉 ALL TESTS PASSED! The implementation is correct.")
    else:
        print("\n❌ Some tests failed. Please review the implementation.")

if __name__ == "__main__":
    main()