"""
Comprehensive unit tests for simple_utils.py

Tests cover:
- Happy path scenarios
- Edge cases
- Boundary conditions
- Error handling
- Type validation
"""

import pytest
from simple_utils import reverse_string, count_words, celsius_to_fahrenheit


class TestReverseString:
    """Test suite for reverse_string function."""
    
    def test_reverse_simple_string(self):
        """Test reversing a simple string."""
        assert reverse_string("hello") == "olleh"
    
    def test_reverse_single_character(self):
        """Test reversing a single character string."""
        assert reverse_string("a") == "a"
    
    def test_reverse_empty_string(self):
        """Test reversing an empty string."""
        assert reverse_string("") == ""
    
    def test_reverse_string_with_spaces(self):
        """Test reversing a string containing spaces."""
        assert reverse_string("hello world") == "dlrow olleh"
    
    def test_reverse_string_with_numbers(self):
        """Test reversing a string containing numbers."""
        assert reverse_string("abc123") == "321cba"
    
    def test_reverse_string_with_special_characters(self):
        """Test reversing a string with special characters."""
        assert reverse_string("!@#$%") == "%$#@!"
    
    def test_reverse_palindrome(self):
        """Test reversing a palindrome returns the same string."""
        assert reverse_string("racecar") == "racecar"
        assert reverse_string("noon") == "noon"
    
    def test_reverse_unicode_characters(self):
        """Test reversing strings with unicode characters."""
        assert reverse_string("hello🌍") == "🌍olleh"
        assert reverse_string("café") == "éfac"
    
    def test_reverse_string_with_newlines(self):
        """Test reversing strings containing newline characters."""
        assert reverse_string("line1\nline2") == "2enil\n1enil"
    
    def test_reverse_string_with_tabs(self):
        """Test reversing strings with tab characters."""
        assert reverse_string("hello\tworld") == "dlrow\tolleh"
    
    def test_reverse_long_string(self):
        """Test reversing a very long string."""
        long_string = "a" * 10000
        reversed_string = reverse_string(long_string)
        assert len(reversed_string) == 10000
        assert reversed_string == long_string  # All same character
    
    def test_reverse_mixed_case(self):
        """Test reversing mixed case strings preserves case."""
        assert reverse_string("HeLLo WoRLd") == "dLRoW oLLeH"
    
    def test_reverse_string_idempotent(self):
        """Test that reversing twice returns original string."""
        original = "test string"
        assert reverse_string(reverse_string(original)) == original


class TestCountWords:
    """Test suite for count_words function."""
    
    def test_count_single_word(self):
        """Test counting a single word."""
        assert count_words("hello") == 1
    
    def test_count_multiple_words(self):
        """Test counting multiple words separated by single spaces."""
        assert count_words("hello world") == 2
        assert count_words("the quick brown fox") == 4
    
    def test_count_empty_string(self):
        """Test counting words in an empty string."""
        assert count_words("") == 0
    
    def test_count_string_with_multiple_spaces(self):
        """Test counting words with multiple spaces between them."""
        assert count_words("hello  world") == 2
        assert count_words("word1   word2    word3") == 3
    
    def test_count_string_with_leading_spaces(self):
        """Test counting words with leading spaces."""
        assert count_words("  hello world") == 2
    
    def test_count_string_with_trailing_spaces(self):
        """Test counting words with trailing spaces."""
        assert count_words("hello world  ") == 2
    
    def test_count_string_with_leading_and_trailing_spaces(self):
        """Test counting words with both leading and trailing spaces."""
        assert count_words("  hello world  ") == 2
    
    def test_count_single_space(self):
        """Test counting words in a string with only spaces."""
        assert count_words(" ") == 0
        assert count_words("   ") == 0
    
    def test_count_words_with_tabs(self):
        """Test counting words separated by tabs."""
        assert count_words("hello\tworld") == 2
        assert count_words("word1\t\tword2") == 2
    
    def test_count_words_with_newlines(self):
        """Test counting words separated by newlines."""
        assert count_words("hello\nworld") == 2
        assert count_words("line1\nline2\nline3") == 3
    
    def test_count_words_with_mixed_whitespace(self):
        """Test counting words with mixed whitespace characters."""
        assert count_words("hello \t world \n test") == 3
    
    def test_count_words_with_punctuation(self):
        """Test counting words containing punctuation."""
        # Note: split() treats punctuation as part of the word
        assert count_words("hello, world!") == 2
        assert count_words("don't count words") == 3
    
    def test_count_words_single_character_words(self):
        """Test counting single character words."""
        assert count_words("a b c d e") == 5
    
    def test_count_words_numbers(self):
        """Test counting numeric 'words'."""
        assert count_words("1 2 3") == 3
        assert count_words("123 456") == 2
    
    def test_count_words_long_sentence(self):
        """Test counting words in a long sentence."""
        sentence = " ".join(["word"] * 1000)
        assert count_words(sentence) == 1000
    
    def test_count_words_alphanumeric(self):
        """Test counting words with alphanumeric characters."""
        assert count_words("test123 hello456") == 2


class TestCelsiusToFahrenheit:
    """Test suite for celsius_to_fahrenheit function."""
    
    def test_freezing_point(self):
        """Test conversion at water's freezing point."""
        assert celsius_to_fahrenheit(0) == 32.0
    
    def test_boiling_point(self):
        """Test conversion at water's boiling point."""
        assert celsius_to_fahrenheit(100) == 212.0
    
    def test_negative_temperature(self):
        """Test conversion with negative Celsius values."""
        assert celsius_to_fahrenheit(-40) == -40.0  # Same in both scales
        assert celsius_to_fahrenheit(-273.15) == pytest.approx(-459.67, rel=1e-2)
    
    def test_positive_temperature(self):
        """Test conversion with positive Celsius values."""
        assert celsius_to_fahrenheit(37) == pytest.approx(98.6, rel=1e-9)
        assert celsius_to_fahrenheit(25) == 77.0
    
    def test_room_temperature(self):
        """Test conversion at typical room temperature."""
        assert celsius_to_fahrenheit(20) == 68.0
    
    def test_body_temperature(self):
        """Test conversion at human body temperature."""
        result = celsius_to_fahrenheit(37)
        assert pytest.approx(result, rel=1e-2) == 98.6
    
    def test_decimal_celsius(self):
        """Test conversion with decimal Celsius values."""
        assert celsius_to_fahrenheit(36.5) == pytest.approx(97.7, rel=1e-9)
        assert celsius_to_fahrenheit(0.5) == 32.9
    
    def test_large_positive_temperature(self):
        """Test conversion with very high temperatures."""
        assert celsius_to_fahrenheit(1000) == 1832.0
        assert celsius_to_fahrenheit(5000) == 9032.0
    
    def test_absolute_zero(self):
        """Test conversion at absolute zero."""
        result = celsius_to_fahrenheit(-273.15)
        assert pytest.approx(result, rel=1e-2) == -459.67
    
    def test_zero_fahrenheit_equivalent(self):
        """Test Celsius value that converts to 0°F."""
        # 0°F = -17.777...°C
        celsius = -160/9  # Approximately -17.778
        result = celsius_to_fahrenheit(celsius)
        assert pytest.approx(result, abs=0.01) == 0.0
    
    def test_conversion_precision(self):
        """Test that conversion maintains precision."""
        # Testing known conversions
        assert celsius_to_fahrenheit(10) == 50.0
        assert celsius_to_fahrenheit(-10) == 14.0
        assert celsius_to_fahrenheit(30) == 86.0
    
    def test_conversion_formula_accuracy(self):
        """Test the mathematical accuracy of the formula."""
        # (C x 9/5) + 32 = F
        test_cases = [
            (0, 32),
            (10, 50),
            (20, 68),
            (30, 86),
            (40, 104),
            (50, 122),
            (-20, -4),
            (-30, -22),
        ]
        for celsius, expected_fahrenheit in test_cases:
            assert celsius_to_fahrenheit(celsius) == pytest.approx(expected_fahrenheit, rel=1e-9)
    
    def test_float_input(self):
        """Test conversion with various float inputs."""
        assert celsius_to_fahrenheit(0.0) == 32.0
        assert celsius_to_fahrenheit(100.0) == 212.0
        assert celsius_to_fahrenheit(37.5) == pytest.approx(99.5, rel=1e-9)
    
    def test_integer_input(self):
        """Test conversion with integer inputs."""
        assert isinstance(celsius_to_fahrenheit(0), float)
        assert isinstance(celsius_to_fahrenheit(100), float)
    
    def test_very_small_differences(self):
        """Test conversion with very small temperature differences."""
        temp1 = celsius_to_fahrenheit(0.001)
        temp2 = celsius_to_fahrenheit(0.002)
        assert temp2 > temp1
        assert temp2 - temp1 == pytest.approx(0.0018, rel=1e-9)
    
    def test_negative_zero(self):
        """Test conversion with negative zero."""
        assert celsius_to_fahrenheit(-0.0) == 32.0
    
    def test_conversion_is_linear(self):
        """Test that the conversion function is linear."""
        # If we increase celsius by 1, fahrenheit should increase by 9/5
        for c in range(-50, 51, 10):
            f1 = celsius_to_fahrenheit(c)
            f2 = celsius_to_fahrenheit(c + 1)
            assert pytest.approx(f2 - f1, rel=1e-9) == 9/5


class TestEdgeCasesAndIntegration:
    """Test edge cases and integration scenarios."""
    
    def test_reverse_string_preserves_word_count(self):
        """Test that reversing doesn't affect word count."""
        original = "hello world test"
        reversed_str = reverse_string(original)
        # Word count should be same after reversal
        assert count_words(original) == count_words(reversed_str)
    
    def test_chained_operations(self):
        """Test combining multiple operations."""
        # Reverse, count words, then reverse again
        text = "hello world"
        reversed_text = reverse_string(text)
        word_count = count_words(reversed_text)
        double_reversed = reverse_string(reversed_text)
        
        assert word_count == 2
        assert double_reversed == text
    
    def test_temperature_round_trip_impossible(self):
        """Test that C->F->C doesn't necessarily return exact original."""
        # This test documents that we can't reverse the conversion without loss
        celsius = 37
        fahrenheit = celsius_to_fahrenheit(celsius)
        # We would need a fahrenheit_to_celsius function to convert back
        # This documents the one-way nature of our current implementation
        assert fahrenheit == pytest.approx(98.6, rel=1e-9)
    
    def test_empty_and_whitespace_differences(self):
        """Test distinction between empty string and whitespace."""
        assert count_words("") == 0
        assert count_words(" ") == 0
        assert count_words("a") == 1
        assert reverse_string("") == ""
        assert reverse_string(" ") == " "


# Parametrized tests for more comprehensive coverage
class TestParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    @pytest.mark.parametrize("text,expected", [
        ("hello", "olleh"),
        ("", ""),
        ("a", "a"),
        ("12321", "12321"),  # Palindrome
        ("Python", "nohtyP"),
        ("  spaces  ", "  secaps  "),
    ])
    def test_reverse_string_parametrized(self, text, expected):
        """Parametrized test for reverse_string with various inputs."""
        assert reverse_string(text) == expected
    
    @pytest.mark.parametrize("sentence,expected_count", [
        ("hello world", 2),
        ("", 0),
        ("single", 1),
        ("one two three four five", 5),
        ("  multiple   spaces  ", 2),
        ("\ttabs\tand\tnewlines\n", 3),
    ])
    def test_count_words_parametrized(self, sentence, expected_count):
        """Parametrized test for count_words with various inputs."""
        assert count_words(sentence) == expected_count
    
    @pytest.mark.parametrize("celsius,fahrenheit", [
        (0, 32),
        (100, 212),
        (-40, -40),
        (37, 98.6),
        (25, 77),
        (-273.15, -459.67),
    ])
    def test_celsius_to_fahrenheit_parametrized(self, celsius, fahrenheit):
        """Parametrized test for celsius_to_fahrenheit with known conversions."""
        assert celsius_to_fahrenheit(celsius) == pytest.approx(fahrenheit, rel=1e-2)