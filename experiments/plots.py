import csv
from .paths import RESULTS_DIR
from statistics import mean
from math import log2
from scipy.stats import linregress

import matplotlib.pyplot as plt

def summarize_quality():
    with open(RESULTS_DIR / "quality.csv", newline="") as file:
        rows = list(csv.DictReader(file))

    summary = []

    for n in range(3, 9):
        gaps = []

        for row in rows:
            if int(row["n"]) == n:
                gaps.append(float(row["gap_pct"]))

        optimal_count = sum(gap == 0 for gap in gaps)

        summary.append({
            "n": n,
            "samples": len(gaps),
            "mean_gap_pct": mean(gaps),
            "max_gap_pct": max(gaps),
            "optimal_rate_pct": 100 * optimal_count / len(gaps)
        })

    with open(RESULTS_DIR / "quality_summary.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=summary[0].keys())

        writer.writeheader()
        writer.writerows(summary)

    return summary

def plot_quality(summary):
    figures_dir = RESULTS_DIR / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    sizes = [row["n"] for row in summary]
    mean_gaps = [row["mean_gap_pct"] for row in summary]
    max_gaps = [row["max_gap_pct"] for row in summary]
    optimal_rates = [row["optimal_rate_pct"] for row in summary]

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, mean_gaps, marker="o", label="Mean gap")
    plt.plot(sizes, max_gaps, marker="s", linestyle="--", label="Maximum gap")

    plt.xlabel("Number of points (n)")
    plt.ylabel("Optimality gap (%)")
    plt.title("Heuristic Solution Quality")
    plt.xticks(sizes)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(figures_dir / "quality_gap.png", dpi=300)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.bar(sizes, optimal_rates)

    plt.xlabel("Number of points (n)")
    plt.ylabel("Optimal solution rate (%)")
    plt.title("Optimal Solution Rate")
    plt.xticks(sizes)
    plt.ylim(0, 100)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(figures_dir / "quality_optimal_rate.png", dpi=300)
    plt.close()

def plot_performance():
    with open(RESULTS_DIR / "timing.csv", newline="") as file:
        rows = list(csv.DictReader(file))

    sizes = [int(row["n"]) for row in rows]

    means = [float(row["mean_ns"]) / 1000000 for row in rows]
    errors = [float(row["half_width_ns"]) / 1000000 for row in rows]

    figures_dir = RESULTS_DIR / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    # Running time plot
    plt.figure(figsize=(8, 5))

    plt.errorbar(sizes, means, yerr=errors,
                 marker="o", capsize=4)

    plt.xlabel("Number of points (n)")
    plt.ylabel("Mean running time (ms)")
    plt.title("Heuristic Running Time (95% CI)")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(figures_dir / "performance_timing.png", dpi=300)
    plt.close()

    # Log-log regression
    log_sizes = [log2(n) for n in sizes]
    log_times = [log2(value) for value in means]

    fit = linregress(log_sizes, log_times)

    coefficient = 2**fit.intercept
    fitted_times = [coefficient * n**fit.slope for n in sizes]

    # Log-log plot
    plt.figure(figsize=(8, 5))

    plt.errorbar(sizes, means, yerr=errors,
                 fmt="o", capsize=4, label="Measured time")

    plt.plot(sizes, fitted_times, linestyle="--",
             label=f"Fit: T(n) = {coefficient:.6f} * n^{fit.slope:.4f}")

    plt.xscale("log", base=2)
    plt.yscale("log", base=2)

    plt.xlabel("Number of points (n)")
    plt.ylabel("Mean running time (ms)")
    plt.title("Log-Log Running Time Fit")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(figures_dir / "performance_loglog.png", dpi=300)
    plt.close()

    # Save regression results
    with open(RESULTS_DIR / "timing_fit.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "slope", "intercept_log2_ms",
            "coefficient_ms", "r_squared"
        ])

        writer.writerow([
            fit.slope, fit.intercept,
            coefficient, fit.rvalue**2
        ])

    print("Slope:", fit.slope)
    print("Coefficient:", coefficient)
    print("R-squared:", fit.rvalue**2)

if __name__ == "__main__":
    summary = summarize_quality()
    plot_quality(summary)
    plot_performance()

    print("All figures saved.")