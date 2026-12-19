import math


def count_primes(n):
    """n'e kadar (n dahil) kaç asal sayı olduğunu döndürür."""
    if n < 2:
        return 0

    is_prime = bytearray([1]) * (n + 1)
    is_prime[0] = is_prime[1] = 0
    is_prime[4::2] = bytes(len(range(4, n + 1, 2)))  # 2'den büyük çift sayıları ele

    for i in range(3, math.isqrt(n) + 1, 2):
        if is_prime[i]:
            is_prime[i * i::2 * i] = bytes(len(range(i * i, n + 1, 2 * i)))

    return sum(is_prime)