import math


def _is_prime(x):
    """x tek ve >= 3 bir sayı olmalı."""
    for i in range(3, math.isqrt(x) + 1, 2):
        if x % i == 0:
            return False
    return True


def count_primes(n):
    """n'e kadar (n dahil) kaç asal sayı olduğunu döndürür."""
    if n < 2:
        return 0
    return 1 + sum(1 for x in range(3, n + 1, 2) if _is_prime(x))  # 1 = asal 2