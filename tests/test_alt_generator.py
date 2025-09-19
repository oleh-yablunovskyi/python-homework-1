import unittest

from alt_generator import alternating_even_odd

class TestGenerator(unittest.TestCase):
    def test_alternating_first_six(self):
        gen = alternating_even_odd()
        got = [next(gen) for _ in range(6)]
        self.assertEqual(got, ["Парне", "Непарне", "Парне", "Непарне", "Парне", "Непарне"])

if __name__ == "__main__":
    unittest.main()
