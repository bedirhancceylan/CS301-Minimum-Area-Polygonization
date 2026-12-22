from src.exact import solve_exact
from src.heuristic import solve_heuristic
from src.contract import check_shape
from src.geometry import is_simple, area2
import csv
import json
from .paths import RESULTS_DIR

from src.generate import generate_points

def compare_solutions(points):
    exact = solve_exact(points)
    heuristic = solve_heuristic(points)

    for result in (exact, heuristic):
        check_shape(points, result)

        if not is_simple(points, result.order):
            raise ValueError("Invalid polygon.")

        if area2(points, result.order) != result.area2:
            raise ValueError("Incorrect area.")

    if heuristic.area2 < exact.area2:
        raise ValueError("Heuristic area is smaller than optimal area.")

    ratio = heuristic.area2 / exact.area2

    gap_pct = 100 * (heuristic.area2 - exact.area2) / exact.area2

    return exact, heuristic, ratio, gap_pct

def run_quality_experiment():
    results_dir = RESULTS_DIR
    inputs_dir = results_dir / "inputs"

    inputs_dir.mkdir(parents=True, exist_ok=True)

    with open(results_dir / "quality.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "id", "n", "bound", "seed",
            "exact_area2", "heuristic_area2",
            "ratio", "gap_pct",
            "exact_order", "heuristic_order", "valid"
        ])

        for n in range(3, 9):
            for seed in range(101, 111):
                points = generate_points(n, 20, seed)
                instance_id = f"n{n:02d}_s{seed}"

                with open(inputs_dir / f"{instance_id}.json", "w") as input_file:
                    json.dump({
                        "id": instance_id,
                        "n": n,
                        "bound": 20,
                        "seed": seed,
                        "points": points
                    }, input_file)

                exact, heuristic, ratio, gap_pct = compare_solutions(points)

                writer.writerow([
                    instance_id, n, 20, seed,
                    exact.area2, heuristic.area2,
                    ratio, gap_pct,
                    exact.order, heuristic.order, True
                ])

            print(f"n = {n}: completed")

    print("Quality experiment completed.")

if __name__ == "__main__":
    run_quality_experiment()