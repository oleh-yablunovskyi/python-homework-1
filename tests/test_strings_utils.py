import unittest

from strings_utils import analyze_case, print_string

class TestStringsUtils(unittest.TestCase):
    def test_analyze_case_upper(self):
        self.assertEqual(analyze_case("HELLO"), "ВСІ ВЕЛИКІ")

    def test_analyze_case_lower(self):
        self.assertEqual(analyze_case("world"), "ВСІ МАЛІ")

    def test_analyze_case_mixed(self):
        self.assertEqual(analyze_case("Hello123"), "ЗМІШАНІ")

    def test_print_string_accepts_str(self):
        try:
            print_string("ok")
        except Exception as e:
            self.fail(f"print_string raised unexpectedly: {e}")

    def test_print_string_raises_on_non_str(self):
        with self.assertRaises(TypeError):
            print_string(123)

if __name__ == "__main__":
    unittest.main()
