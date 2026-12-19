import time
import tracemalloc

from .algorithms import ALGORITHMS


def measure_time(func, n, repeats=3):
    """func(n)'i birkaç kez çalıştırır; (sonuç, en iyi süre) döndürür."""
    best = float("inf")
    result = None
    for _ in range(repeats):
        start = time.perf_counter()
        result = func(n)
        best = min(best, time.perf_counter() - start)
    return result, best


def measure_memory(func, n):
    """func(n) sırasındaki en yüksek bellek kullanımını bayt olarak döndürür."""
    tracemalloc.start()
    func(n)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak


def run_benchmark(n_values, repeats=3):
    """Her algoritmayı her n için çalıştırır.

    Süre ve bellek ayrı çalıştırmalarda ölçülür, çünkü tracemalloc süreyi yavaşlatır.
    """
    results = {name: {"n": [], "time": [], "memory": []} for name in ALGORITHMS}

    for n in n_values:
        counts = {}
        for name, algo in ALGORITHMS.items():
            count, elapsed = measure_time(algo["func"], n, repeats)
            peak = measure_memory(algo["func"], n)
            counts[name] = count

            results[name]["n"].append(n)
            results[name]["time"].append(elapsed)
            results[name]["memory"].append(peak)
            print(f"n={n:>10,} | {name:<15} asal={count:>8,}  süre={elapsed:.4f}s  bellek={peak / 1024:.1f} KB")

        if len(set(counts.values())) > 1:
            raise RuntimeError(f"Algoritmalar n={n} için farklı sonuç verdi: {counts}")

    return results