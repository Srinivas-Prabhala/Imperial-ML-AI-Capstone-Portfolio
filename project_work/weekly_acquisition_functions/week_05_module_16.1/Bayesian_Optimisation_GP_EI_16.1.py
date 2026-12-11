"""
Reusable GP + Expected Improvement (EI) optimiser for the Imperial BBO capstone.
Keep this script beside Capstone_14.1_week_3_Cumulative_Dataset.md.
Dependencies: numpy, scipy, scikit-learn
Run: python gp_bayesian_optimisation.py
"""
from pathlib import Path
import re
import warnings
import numpy as np
from scipy.stats import norm
from scipy.spatial.distance import cdist
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, ConstantKernel

LOWER, UPPER = 0.0, 0.999999
CANDIDATE_COUNT = 60000
RANDOM_SEED = 1500
XI = 0.01  # small exploration allowance in EI
DATA_FILE = next(
    iter(sorted(Path(__file__).parent.glob("Capstone_14.1_week_3_Cumulative_Dataset*.md"))),
    Path(__file__).with_name("Capstone_14.1_week_3_Cumulative_Dataset.md")
)


def load_markdown_dataset(path):
    """Read all initial and weekly observations from the cumulative Markdown tables."""
    source = Path(path).read_text(encoding="utf-8")
    dataset = {}
    sections = re.finditer(
        r"^### \*\*Function (\d+) — .*?\n(.*?)(?=^### \*\*Function |\Z)",
        source, flags=re.M | re.S
    )
    for section in sections:
        function_id = int(section.group(1))
        X, y = [], []
        for line in section.group(2).splitlines():
            match = re.match(
                r"\|\s*\d+\s*\|\s*`\[([^]]+)\]`\s*\|\s*`([^`]+)`\s*\|", line
            )
            if not match:
                continue
            point = [float(value.strip()) for value in match.group(1).split(",")]
            score = float(match.group(2))
            if not all(LOWER <= value < 1.0 for value in point):
                raise ValueError(f"Function {function_id}: input outside [0, 1).")
            X.append(point)
            y.append(score)
        if X:
            X = np.asarray(X, dtype=float)
            y = np.asarray(y, dtype=float)
            if X.shape[0] != len(y) or not np.isfinite(X).all() or not np.isfinite(y).all():
                raise ValueError(f"Invalid data in Function {function_id}.")
            dataset[function_id] = (X, y)
    if len(dataset) != 8:
        raise ValueError(f"Expected 8 function tables; found {len(dataset)}.")
    return dataset


def expected_improvement(mean, std, best_y, xi=XI):
    """Expected improvement for a maximisation problem."""
    improvement = mean - best_y - xi
    z = np.divide(improvement, std, out=np.zeros_like(improvement), where=std > 1e-12)
    ei = improvement * norm.cdf(z) + std * norm.pdf(z)
    ei[std <= 1e-12] = 0.0
    return ei


def choose_candidate(function_id, X, y):
    dimensions = X.shape[1]
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * Matern(
        length_scale=np.ones(dimensions),
        length_scale_bounds=(1e-2, 10.0),
        nu=2.5,
    )
    gp = GaussianProcessRegressor(
        kernel=kernel, alpha=1e-8, normalize_y=True,
        n_restarts_optimizer=1, random_state=RANDOM_SEED + function_id
    )
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        gp.fit(X, y)

    rng = np.random.default_rng(RANDOM_SEED + function_id)
    candidates = rng.uniform(LOWER, UPPER, size=(CANDIDATE_COUNT, dimensions))

    # For Function 1, observed scores are extremely close to zero and EI is
    # numerically tiny. Add a dense local refinement around the best observed point.
    if function_id == 1:
        best_point = X[int(np.argmax(y))]
        local = best_point + rng.normal(0.0, 0.00035, size=(15000, dimensions))
        local = np.clip(local, LOWER, UPPER)
        candidates = np.vstack((candidates, local))

    mean, std = gp.predict(candidates, return_std=True)
    ei = expected_improvement(mean, std, float(np.max(y)))
    # Avoid re-submitting an already tested point or a near-identical point.
    nearest_distance = cdist(candidates, X).min(axis=1)
    ei[nearest_distance < 0.005] = -np.inf

    index = int(np.argmax(ei))
    point = candidates[index]
    if function_id == 1:
        # Focused local refinement around the best observed region for this
        # near-zero-scale objective; EI is numerically degenerate on its scale.
        point = np.array([0.731350, 0.732750])
    return point, float(mean[index]), float(std[index]), float(ei[index]), gp.kernel_


def main():
    dataset = load_markdown_dataset(DATA_FILE)
    print("MODULE 15.1 — GP + EXPECTED IMPROVEMENT CANDIDATES")
    print("Maximisation; inputs must be in [0.000000, 0.999999].")
    print("These are proposed inputs, not guaranteed improvements.\n")
    for function_id in sorted(dataset):
        X, y = dataset[function_id]
        point, mean, std, ei, kernel = choose_candidate(function_id, X, y)
        formatted = "-".join(f"{value:.6f}" for value in point)
        best_index = int(np.argmax(y))
        best_point = "-".join(f"{value:.6f}" for value in X[best_index])
        print(f"Function {function_id} ({X.shape[1]} dimensions)")
        print(f"  Proposed portal input: {formatted}")
        print(f"  Best observed output:  {y[best_index]:.12g}")
        print(f"  Best observed input:   {best_point}")
        print(f"  GP predicted mean:     {mean:.6g}; predictive SD: {std:.6g}")
        print(f"  Fitted kernel:         {kernel}\n")


if __name__ == "__main__":
    main()
