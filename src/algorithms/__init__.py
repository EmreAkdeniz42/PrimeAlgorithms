import math

from . import sieve, trial_division

# Yeni algoritma eklemek için: dosyayı bu klasöre koy, buraya bir giriş ekle.
ALGORITHMS = {
    "Trial Division": {
        "func": trial_division.count_primes,
        "label": "O(n√n)",
        "model": lambda n: n * math.sqrt(n),
    },
    "Sieve": {
        "func": sieve.count_primes,
        "label": "O(n log log n)",
        "model": lambda n: n * math.log(math.log(max(n, 3))),
    },
}