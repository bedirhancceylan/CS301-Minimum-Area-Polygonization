# CS301 — Minimum Area Polygonization

Fall 2026–2027 | Group 5

This project implements a brute-force exact solver and a four-rotation heuristic for the Minimum Area Polygonization problem. It also includes shared geometry functions, a random instance generator, unit tests and experiments.

## Setup

The original performance measurements were collected on a MacBook Air (Apple M2, macOS) with Python 3.14.6. The pinned experiment dependencies support Python 3.12 or later. From the repository root (or `Source_Codes` in the course submission):

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate` instead. The solvers and unit tests only require the Python standard library. SciPy is used for confidence intervals and regression, and Matplotlib is used for plots.

## Input and output

The input is a tuple of distinct integer coordinate pairs. At least three points are required and they must not all be collinear. Invalid inputs raise `ValueError`.

Both solvers return a `Solution(order, area2)`. The order is a tuple of zero-based indices, each used exactly once. The closing edge is implicit. The actual area is `area2 / 2`. The exact solver has a defensive `None` return if no simple polygon is found.

- `src/exact.py`: exhaustive search with a fixed starting point and reverse-order filtering; returns an optimal solution.
- `src/heuristic.py`: tests rotations of 0°, 90°, 180° and 270°, sorts points by polar angle and returns the smallest-area candidate. It guarantees a valid polygon for valid input, but not the global optimum.
- `src/geometry.py`: orientation, intersection, input validation, simplicity and doubled-area functions.
- `src/contract.py`: shared solution type and result-format checks.
- `src/generate.py`: seeded random point generator. The parameters are `n`, `bound` and `seed`. Points are sampled without replacement in the integer square [-bound, bound] × [-bound, bound]. If the sample is all collinear, one point is replaced; this repair changes the distribution.

The shared `check_shape(points, result)` checks the result format, not geometry. Use `is_simple(points, order)` and `area2(points, order)` to check the polygon and its area. The geometry helpers assume validated input points.

## Example

```python
from src.exact import solve_exact
from src.heuristic import solve_heuristic

points = ((0, 0), (6, 0), (6, 4), (0, 4), (2, 1))

exact = solve_exact(points)
heuristic = solve_heuristic(points)

print(exact.order, exact.area2 / 2)          # (0, 1, 2, 4, 3), 15.0
print(heuristic.order, heuristic.area2 / 2)  # (0, 1, 4, 2, 3), 16.0
```

The exact search has factorial running time and is intended for small inputs.

## Running tests

From the repository root (or `Source_Codes` in the course submission):

```sh
python -B -m unittest discover -s tests -v
```

The suite contains 32 tests, including 17 heuristic tests and 15 shared geometry, exact solver and generator tests.

## Running experiments

The experiment scripts read and write `Experiment_Results/` at the repository root (or next to `Source_Codes` in the course submission). From the repository root (or `Source_Codes` in the course submission):

```sh
python -B -m experiments.quality
python -B -m experiments.timing
python -B -m experiments.plots
```

The quality experiment compares both solvers on the same 60 seeded inputs for n = 3 to 8. The performance experiment measures the heuristic for 12 sizes from 16 to 32,768 points, with 30 pilot measurements per size and a separate main sample; the reported confidence level is 95%. The plotting script creates the quality summaries and running-time regression from the CSV outputs.

**Important:** the submitted result files contain the original experiment data. Running the scripts again overwrites the corresponding files, and new runtime measurements depend on your machine and system load. To preserve the submitted data, run experiments on a separate copy of this folder or back up `Experiment_Results` first. To regenerate charts alone from the original data, run only the plotting script (preferably in a copy as well).

## Experimental results

The two solvers have different trade-offs. The exact solver guarantees the minimum area, while the heuristic guarantees a simple polygon and scales to much larger inputs.

| Algorithm | Worst-case time (unit-cost model) | Auxiliary space | Guarantee |
|---|---|---|---|
| Exact search | Θ(n!) | Θ(n) | Minimum area |
| Four-rotation heuristic | Θ(n log n) | Θ(n) | Valid simple polygon |

### Running time

The heuristic was measured at 12 input sizes from 16 to 32,768 points, using 940 main measurements and 360 pilot measurements. All 95% confidence intervals meet the relative half-width requirement of `b/a < 0.1`. The fitted model over the measured range is `T(n) ≈ 0.002637 n^1.1441 ms` (R² = 0.99965).

![Heuristic mean running time with 95% confidence intervals](Experiment_Results/figures/performance_timing.png)

![Log-log running time and fitted regression](Experiment_Results/figures/performance_loglog.png)

### Solution quality

Across 60 shared test instances (3–8 points), all heuristic solutions were valid and 37 (61.67%) were optimal. The mean area gap was 15.09%, with a maximum observed gap of 170.65%. These results describe the tested inputs; they do not establish an approximation ratio.

![Mean and maximum optimality gaps by input size](Experiment_Results/figures/quality_gap.png)

![Percentage of instances for which the heuristic found the optimum](Experiment_Results/figures/quality_optimal_rate.png)

## Saved experiment results

| File or directory | Content |
|---|---|
| `quality.csv` | Exact and heuristic solutions, validity, ratios and percentage gaps |
| `inputs/` | 60 JSON input instances used for quality testing |
| `quality_summary.csv` | Mean/maximum quality gaps and optimal solution rates |
| `timing_pilot.csv` | 360 pilot runtime measurements |
| `timing_raw.csv` | 940 main runtime measurements |
| `timing.csv` | Mean times, sample counts, 95% confidence intervals and b/a values |
| `timing_fit.csv` | Log-log regression slope, intercept, coefficient and R² |
| `functional_tests.txt` | Original unit test output |
| `figures/` | Running time, fitted regression, quality gaps and optimal solution rate |

The timing files record the input sizes, bounds and seeds needed to reconstruct the measured inputs.

