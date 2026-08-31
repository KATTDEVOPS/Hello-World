import unittest

from fibonacci import fib_iterative, fib_memo, fib_recursive

KNOWN_SEQUENCE = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]


class FibonacciTests(unittest.TestCase):
    def test_iterative_matches_known_sequence(self):
        self.assertEqual([fib_iterative(i) for i in range(len(KNOWN_SEQUENCE))], KNOWN_SEQUENCE)

    def test_memo_matches_known_sequence(self):
        self.assertEqual([fib_memo(i) for i in range(len(KNOWN_SEQUENCE))], KNOWN_SEQUENCE)

    def test_recursive_matches_known_sequence(self):
        self.assertEqual([fib_recursive(i) for i in range(len(KNOWN_SEQUENCE))], KNOWN_SEQUENCE)

    def test_base_cases(self):
        for fib in (fib_iterative, fib_memo, fib_recursive):
            self.assertEqual(fib(0), 0)
            self.assertEqual(fib(1), 1)

    def test_implementations_agree_for_larger_n(self):
        for n in (15, 20, 25):
            self.assertEqual(fib_iterative(n), fib_memo(n))
            self.assertEqual(fib_iterative(n), fib_recursive(n))


if __name__ == "__main__":
    unittest.main()
