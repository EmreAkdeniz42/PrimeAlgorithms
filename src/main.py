import sys

from .benchmark import run_benchmark
from .plotting import plot_results

POINTS = 40  # grafikte kaç nokta olacak


def main():
    if len(sys.argv) > 1:
        text = sys.argv[1]
    else:
        text = input("Maksimum n değeri (örn. 200000): ")

    try:
        n = int(text.replace("_", "").replace(",", ""))
    except ValueError:
        raise SystemExit("Lütfen tam sayı gir, örn: 200000")
    if n < 100:
        raise SystemExit("n en az 100 olmalı.")

    step = max(n // POINTS, 1)
    n_values = list(range(step, n + 1, step))

    results = run_benchmark(n_values)
    out_path = plot_results(results, f"results/plot_n{n}.png")
    print(f"\nGrafik kaydedildi: {out_path}")


if __name__ == "__main__":
    main()