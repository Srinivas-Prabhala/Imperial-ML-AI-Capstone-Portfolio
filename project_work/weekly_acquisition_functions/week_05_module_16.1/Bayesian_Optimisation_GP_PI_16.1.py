"""
Reusable Gaussian Process optimiser for the Imperial BBO capstone.
Acquisition function: Probability of Improvement (PI)
Targets: Functions 1, 2, 3 and 6 (the functions without a new best in Week 4).

Keep this script in the same folder as:
    Capstone_15.1_week_4_Cumulative_Dataset.md

Dependencies: numpy, scipy, scikit-learn
Run:
    python gp_bayesian_optimisation_GP_PI.py

This script proposes candidate inputs only. It does not guarantee an improvement.
All objectives are treated as maximisation problems.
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
RANDOM_SEED = 1600

# Acquisition-function settings; adjust only if the experiment calls for it.
XI = 0.01  # minimum improvement margin for PI

# Week 4 cumulative dataset is the default. The Week 3 file is a fallback.
DATA_FILE = next(
    iter(sorted(Path(__file__).parent.glob(
        "Capstone_15.1_week_4_Cumulative_Dataset*.md"
    ))),
    Path(__file__).with_name("Capstone_15.1_week_4_Cumulative_Dataset.md")
)

# Only functions that did not produce a new best in Week 4.
TARGET_FUNCTIONS = (1, 2, 3, 6)


def load_markdown_dataset(path):
    """Load all initial and weekly observations from cumulative Markdown tables."""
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
                r"\|\s*\d+\s*\|\s*`\[([^]]+)\]`\s*\|\s*`([^`]+)`\s*\|",
                line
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
            if (X.shape[0] != len(y) or not np.isfinite(X).all()
                    or not np.isfinite(y).all()):
                raise ValueError(f"Invalid data in Function {function_id}.")
            dataset[function_id] = (X, y)

    missing = [fid for fid in TARGET_FUNCTIONS if fid not in dataset]
    if missing:
        raise ValueError(
            f"Missing function tables: {missing}. Check the cumulative Markdown file."
        )
    return dataset


def probability_of_improvement(mean, std, best_y):
    """PI for maximisation: probability of exceeding best_y by at least XI."""
    std = np.asarray(std, dtype=float)
    mean = np.asarray(mean, dtype=float)
    scores = np.zeros_like(mean)
    valid = std > 1e-12
    if np.any(valid):
        z = (mean[valid] - best_y - XI) / std[valid]
        scores[valid] = norm.cdf(z)
    return scores


def choose_candidate(function_id, X, y):
    """Fit a GP and select the candidate with the highest acquisition score."""
    dimensions = X.shape[1]
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * Matern(
        length_scale=np.ones(dimensions),
        length_scale_bounds=(1e-2, 10.0),
        nu=2.5,
    )
    gp = GaussianProcessRegressor(
        kernel=kernel,
        alpha=1e-8,
        normalize_y=True,
        n_restarts_optimizer=1,
        random_state=RANDOM_SEED + function_id,
    )

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        gp.fit(X, y)

    rng = np.random.default_rng(RANDOM_SEED + function_id)
    candidates = rng.uniform(LOWER, UPPER, size=(CANDIDATE_COUNT, dimensions))

    mean, std = gp.predict(candidates, return_std=True)
    acquisition = probability_of_improvement(mean, std, float(np.max(y)))

    # Avoid resubmitting an existing point or a near-identical point.
    nearest_distance = cdist(candidates, X).min(axis=1)
    acquisition[nearest_distance < 0.005] = -np.inf

    index = int(np.argmax(acquisition))
    if not np.isfinite(acquisition[index]):
        raise RuntimeError(
            f"No valid candidate found for Function {function_id}. "
            "Try increasing CANDIDATE_COUNT."
        )

    return (
        candidates[index],
        float(mean[index]),
        float(std[index]),
        float(acquisition[index]),
        gp.kernel_,
    )


def main():
    dataset = load_markdown_dataset(DATA_FILE)
    print("MODULE 16.1 — GP + Probability of Improvement (PI) CANDIDATES")
    print("Target functions: 1, 2, 3 and 6 (no new best in Week 4).")
    print("Maximisation; inputs must be in [0.000000, 0.999999].")
    print("Proposed inputs are not guaranteed improvements.\n")

    for function_id in TARGET_FUNCTIONS:
        X, y = dataset[function_id]
        point, mean, std, score, kernel = choose_candidate(function_id, X, y)
        formatted = "-".join(f"{value:.6f}" for value in point)
        best_index = int(np.argmax(y))
        best_point = "-".join(f"{value:.6f}" for value in X[best_index])

        print(f"Function {function_id} ({X.shape[1]} dimensions)")
        print(f"  Proposed portal input: {formatted}")
        print(f"  Best observed output:  {y[best_index]:.12g}")
        print(f"  Best observed input:   {best_point}")
        print(f"  GP predicted mean:     {mean:.6g}; predictive SD: {std:.6g}")
        print(f"  PI score: {score:.6g}")
        print(f"  Fitted kernel:         {kernel}\\n")


if __name__ == "__main__":
    main()
