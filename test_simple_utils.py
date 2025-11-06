# test_simple_utils.py - Comprehensive unit tests for simple_utils.py
import unittest
from simple_utils import reverse_string, count_words, celsius_to_fahrenheit


class TestReverseString(unittest.TestCase):
    """Test suite for reverse_string function."""
    
    def test_reverse_simple_string(self):
        """Test reversing a simple string."""
        self.assertEqual(reverse_string("hello"), "olleh")
    
    def test_reverse_empty_string(self):
        """Test reversing an empty string."""
        self.assertEqual(reverse_string(""), "")
    
    def test_reverse_single_character(self):
        """Test reversing a single character."""
        self.assertEqual(reverse_string("a"), "a")
    
    def test_reverse_palindrome(self):
        """Test reversing a palindrome returns the same string."""
        self.assertEqual(reverse_string("racecar"), "racecar")
        self.assertEqual(reverse_string("noon"), "noon")
    
    def test_reverse_string_with_spaces(self):
        """Test reversing a string with spaces."""
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")
    
    def test_reverse_string_with_special_characters(self):
        """Test reversing a string with special characters."""
        self.assertEqual(reverse_string("hello!@#$%"), "%$#@!olleh")
    
    def test_reverse_string_with_numbers(self):
        """Test reversing a string with numbers."""
        self.assertEqual(reverse_string("abc123"), "321cba")
    
    def test_reverse_string_with_unicode(self):
        """Test reversing a string with Unicode characters."""
        self.assertEqual(reverse_string("hello🌍"), "🌍olleh")
        self.assertEqual(reverse_string("café"), "éfac")
    
    def test_reverse_string_with_newlines(self):
        """Test reversing a string with newlines."""
        self.assertEqual(reverse_string("line1\nline2"), "2enil\n1enil")
    
    def test_reverse_string_with_tabs(self):
        """Test reversing a string with tabs."""
        self.assertEqual(reverse_string("hello\tworld"), "dlrow\tolleh")
    
    def test_reverse_very_long_string(self):
        """Test reversing a very long string."""
        long_string = "a" * 10000
        self.assertEqual(reverse_string(long_string), long_string)
    
    def test_reverse_string_whitespace_only(self):
        """Test reversing a string with only whitespace."""
        self.assertEqual(reverse_string("   "), "   ")
        self.assertEqual(reverse_string("\t\t"), "\t\t")


class TestCountWords(unittest.TestCase):
    """Test suite for count_words function."""
    
    def test_count_words_simple_sentence(self):
        """Test counting words in a simple sentence."""
        self.assertEqual(count_words("hello world"), 2)
    
    def test_count_words_single_word(self):
        """Test counting a single word."""
        self.assertEqual(count_words("hello"), 1)
    
    def test_count_words_empty_string(self):
        """Test counting words in an empty string."""
        self.assertEqual(count_words(""), 0)
    
    def test_count_words_multiple_spaces(self):
        """Test counting words with multiple spaces between them."""
        self.assertEqual(count_words("hello    world"), 2)
    
    def test_count_words_leading_trailing_spaces(self):
        """Test counting words with leading and trailing spaces."""
        self.assertEqual(count_words("  hello world  "), 2)
    
    def test_count_words_tabs_as_delimiters(self):
        """Test counting words separated by tabs."""
        self.assertEqual(count_words("hello\tworld"), 2)
    
    def test_count_words_newlines_as_delimiters(self):
        """Test counting words separated by newlines."""
        self.assertEqual(count_words("hello\nworld"), 2)
    
    def test_count_words_mixed_whitespace(self):
        """Test counting words with mixed whitespace."""
        self.assertEqual(count_words("hello \t\n world"), 2)
    
    def test_count_words_with_punctuation(self):
        """Test counting words with punctuation (counts as part of words)."""
        self.assertEqual(count_words("hello, world!"), 2)
    
    def test_count_words_long_sentence(self):
        """Test counting words in a longer sentence."""
        sentence = "The quick brown fox jumps over the lazy dog"
        self.assertEqual(count_words(sentence), 9)
    
    def test_count_words_whitespace_only(self):
        """Test counting words in whitespace-only string."""
        self.assertEqual(count_words("   "), 0)
        self.assertEqual(count_words("\t\t\t"), 0)
        self.assertEqual(count_words("\n\n"), 0)
    
    def test_count_words_special_characters(self):
        """Test counting words with special characters."""
        self.assertEqual(count_words("hello@world#test"), 1)
    
    def test_count_words_numbers(self):
        """Test counting words that are numbers."""
        self.assertEqual(count_words("123 456 789"), 3)
    
    def test_count_words_hyphenated_words(self):
        """Test counting hyphenated words (counted as one word)."""
        self.assertEqual(count_words("mother-in-law"), 1)
    
    def test_count_words_contractions(self):
        """Test counting contractions (counted as one word)."""
        self.assertEqual(count_words("don't can't won't"), 3)


class TestCelsiusToFahrenheit(unittest.TestCase):
    """Test suite for celsius_to_fahrenheit function."""
    
    def test_celsius_to_fahrenheit_zero(self):
        """Test converting 0 degrees Celsius (freezing point of water)."""
        self.assertEqual(celsius_to_fahrenheit(0), 32.0)
    
    def test_celsius_to_fahrenheit_hundred(self):
        """Test converting 100 degrees Celsius (boiling point of water)."""
        self.assertEqual(celsius_to_fahrenheit(100), 212.0)
    
    def test_celsius_to_fahrenheit_negative(self):
        """Test converting negative Celsius values."""
        self.assertEqual(celsius_to_fahrenheit(-40), -40.0)
    
    def test_celsius_to_fahrenheit_positive(self):
        """Test converting positive Celsius values."""
        self.assertEqual(celsius_to_fahrenheit(37), 98.6)
    
    def test_celsius_to_fahrenheit_room_temperature(self):
        """Test converting room temperature (approximately 20°C)."""
        self.assertEqual(celsius_to_fahrenheit(20), 68.0)
    
    def test_celsius_to_fahrenheit_decimal_input(self):
        """Test converting decimal Celsius values."""
        self.assertAlmostEqual(celsius_to_fahrenheit(36.5), 97.7, places=1)
    
    def test_celsius_to_fahrenheit_very_cold(self):
        """Test converting very cold temperatures."""
        self.assertEqual(celsius_to_fahrenheit(-273.15), -459.67)
    
    def test_celsius_to_fahrenheit_very_hot(self):
        """Test converting very hot temperatures."""
        self.assertEqual(celsius_to_fahrenheit(1000), 1832.0)
    
    def test_celsius_to_fahrenheit_negative_decimal(self):
        """Test converting negative decimal Celsius values."""
        self.assertAlmostEqual(celsius_to_fahrenheit(-10.5), 13.1, places=1)
    
    def test_celsius_to_fahrenheit_small_positive(self):
        """Test converting small positive values."""
        self.assertAlmostEqual(celsius_to_fahrenheit(0.5), 32.9, places=1)
    
    def test_celsius_to_fahrenheit_formula_accuracy(self):
        """Test the formula accuracy with various known conversions."""
        test_cases = [
            (25, 77.0),
            (30, 86.0),
            (-20, -4.0),
            (15, 59.0),
        ]
        for celsius, expected_fahrenheit in test_cases:
            with self.subTest(celsius=celsius):
                self.assertEqual(celsius_to_fahrenheit(celsius), expected_fahrenheit)
    
    def test_celsius_to_fahrenheit_integer_input(self):
        """Test that integer inputs work correctly."""
        result = celsius_to_fahrenheit(10)
        self.assertEqual(result, 50.0)
        self.assertIsInstance(result, float)
    
    def test_celsius_to_fahrenheit_float_input(self):
        """Test that float inputs work correctly."""
        result = celsius_to_fahrenheit(10.0)
        self.assertEqual(result, 50.0)
        self.assertIsInstance(result, float)
    
    def test_celsius_to_fahrenheit_absolute_zero(self):
        """Test converting absolute zero (-273.15°C)."""
        result = celsius_to_fahrenheit(-273.15)
        self.assertAlmostEqual(result, -459.67, places=2)
    
    def test_celsius_to_fahrenheit_body_temperature(self):
        """Test converting normal human body temperature (37°C)."""
        result = celsius_to_fahrenheit(37)
        self.assertAlmostEqual(result, 98.6, places=1)


class TestEdgeCasesAndErrorHandling(unittest.TestCase):
    """Test suite for edge cases and potential error conditions."""
    
    def test_reverse_string_type_preservation(self):
        """Test that reverse_string returns a string."""
        result = reverse_string("hello")
        self.assertIsInstance(result, str)
    
    def test_count_words_type_preservation(self):
        """Test that count_words returns an integer."""
        result = count_words("hello world")
        self.assertIsInstance(result, int)
    
    def test_celsius_to_fahrenheit_type_preservation(self):
        """Test that celsius_to_fahrenheit returns a number."""
        result = celsius_to_fahrenheit(25)
        self.assertIsInstance(result, (int, float))
    
    def test_reverse_string_idempotent(self):
        """Test that reversing twice returns the original string."""
        original = "hello world"
        self.assertEqual(reverse_string(reverse_string(original)), original)
    
    def test_celsius_conversion_symmetry(self):
        """Test celsius to fahrenheit conversion with multiple values."""
        test_values = [0, 25, 100, -40, 37.5]
        for celsius in test_values:
            with self.subTest(celsius=celsius):
                fahrenheit = celsius_to_fahrenheit(celsius)
                # Verify the formula: F = (C x 9/5) + 32
                expected = (celsius * 9/5) + 32
                self.assertAlmostEqual(fahrenheit, expected, places=10)


class TestIntegrationScenarios(unittest.TestCase):
    """Integration tests combining multiple functions."""
    
    def test_reverse_and_count_words(self):
        """Test combining reverse_string and count_words."""
        sentence = "hello world"
        reversed_sentence = reverse_string(sentence)
        # Word count should be the same after reversing
        self.assertEqual(count_words(sentence), count_words(reversed_sentence))
    
    def test_temperature_conversion_round_trip(self):
        """Test temperature conversion concepts (one-way only in our case)."""
        celsius = 25
        fahrenheit = celsius_to_fahrenheit(celsius)
        # Just verify the conversion is correct
        self.assertEqual(fahrenheit, 77.0)
    
    def test_multiple_operations_on_same_string(self):
        """Test performing multiple operations on the same string."""
        text = "The quick brown fox"
        reversed_text = reverse_string(text)
        word_count_original = count_words(text)
        word_count_reversed = count_words(reversed_text)
        
        self.assertEqual(word_count_original, 4)
        self.assertEqual(word_count_reversed, 4)
        self.assertEqual(reversed_text, "xof nworb kciuq ehT")


if __name__ == '__main__':
    unittest.main()