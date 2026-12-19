from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # ekran açmadan doğrudan dosyaya çiz
import matplotlib.pyplot as plt

from .algorithms import ALGORITHMS


def fit_scale(xs, ys, model):
    """Teorik eğriyi veriye en küçük kareler yöntemiyle ölçekler."""
    m = [model(x) for x in xs]
    return sum(y * v for y, v in zip(ys, m)) / sum(v * v for v in m)


def plot_results(results, out_path):
    fig, (ax_time, ax_mem) = plt.subplots(1, 2, figsize=(13, 5))

    for i, (name, data) in enumerate(results.items()):
        color = f"C{i}"
        ns = data["n"]
        algo = ALGORITHMS[name]

        ax_time.plot(ns, data["time"], marker="o", markersize=3, color=color, label=name)
        scale = fit_scale(ns, data["time"], algo["model"])
        ax_time.plot(ns, [scale * algo["model"](n) for n in ns], "--", color=color,
                     alpha=0.6, label=f"{algo['label']} (teorik)")

        ax_mem.plot(ns, [m / 1024 for m in data["memory"]], marker="o", markersize=3,
                    color=color, label=name)

    ax_time.set(title="Çalışma süresi", xlabel="n", ylabel="Süre (saniye)")
    ax_mem.set(title="En yüksek bellek kullanımı", xlabel="n", ylabel="Bellek (KB)", yscale="log")

    for ax in (ax_time, ax_mem):
        ax.grid(True, alpha=0.3)
        ax.legend()

    fig.tight_layout()
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path