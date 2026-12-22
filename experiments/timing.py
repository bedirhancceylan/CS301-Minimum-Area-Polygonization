from time import perf_counter_ns

from src.heuristic import solve_heuristic
from src.generate import generate_points

from statistics import mean, stdev
from math import sqrt
from scipy.stats import t
import csv
from .paths import RESULTS_DIR
from math import ceil


def measure_runtime(points):
    start = perf_counter_ns()

    result = solve_heuristic(points)

    end = perf_counter_ns()

    return end - start

def calculate_statistics(times, confidence=0.95):
    N = len(times)
    a = mean(times)
    s = stdev(times)

    critical = t.ppf((1 + confidence) / 2, N - 1)

    b = critical * s / sqrt(N)

    return {
        "N": N,
        "mean_ns": a,
        "std_ns": s,
        "confidence_level": confidence,
        "half_width_ns": b,
        "ci_low_ns": a - b,
        "ci_high_ns": a + b,
        "relative_half_width": b / a
    }

def collect_times(n, count, first_seed, writer):
    times = []

    for run in range(count):
        seed = first_seed + run

        points = generate_points(n, 100000, seed)
        runtime = measure_runtime(points)

        times.append(runtime)

        writer.writerow([n, 100000, seed, run + 1, runtime])

    return times

def estimate_sample_count(stats):
    a = stats["mean_ns"]
    s = stats["std_ns"]

    estimated = ceil((2 * s / (0.06 * a))**2)

    return min(500, max(40, estimated))

def run_performance_experiment():
    results_dir = RESULTS_DIR
    results_dir.mkdir(exist_ok=True)

    sizes = (16, 32, 64, 128, 256, 512, 1024,
             2048, 4096, 8192, 16384, 32768)

    summary = []

    with open(results_dir / "timing_pilot.csv", "w", newline="") as pilot_file, \
         open(results_dir / "timing_raw.csv", "w", newline="") as raw_file:

        pilot_writer = csv.writer(pilot_file)
        raw_writer = csv.writer(raw_file)

        header = ["n", "bound", "seed", "run", "time_ns"]

        pilot_writer.writerow(header)
        raw_writer.writerow(header)

        for n in sizes:
            # Warm-up
            measure_runtime(generate_points(n, 100000, 0))

            pilot_times = collect_times(n, 30, n * 10000, pilot_writer)
            pilot_stats = calculate_statistics(pilot_times)

            N = estimate_sample_count(pilot_stats)

            times = collect_times(n, N, n * 10000 + 1000, raw_writer)
            stats = calculate_statistics(times)

            stats["passed"] = stats["relative_half_width"] < 0.1

            summary.append({"n": n, **stats})

            print(
                f"n={n}, N={N}, "
                f"b/a={stats['relative_half_width']:.4f}, "
                f"passed={stats['passed']}",
                flush=True
            )

    with open(results_dir / "timing.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=summary[0].keys())

        writer.writeheader()
        writer.writerows(summary)

if __name__ == "__main__":
    run_performance_experiment()