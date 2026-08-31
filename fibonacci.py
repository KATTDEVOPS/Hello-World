from functools import lru_cache


def fib_recursive(n):
    """Naive recursion. Simple but exponential time O(2^n) - slow past n~35."""
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


@lru_cache(maxsize=None)
def fib_memo(n):
    """Top-down recursion with memoization. O(n) time, O(n) space."""
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


def fib_iterative(n):
    """Bottom-up loop. O(n) time, O(1) space - the practical default."""
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    n = 10
    print(f"First {n + 1} Fibonacci numbers:")
    print([fib_iterative(i) for i in range(n + 1)])
