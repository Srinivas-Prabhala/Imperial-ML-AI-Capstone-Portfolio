STRATEGY = 'PI'
TARGET_FUNCTIONS = (1, 3, 8)


import json
import re
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import norm
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern


# Module 19.1 / Week 8 candidate-generation settings
DATA_FILE = Path(__file__).with_name("Module_18.1_Notebook(1).ipynb")
RANDOM_SEED = 1901
N_CANDIDATES = 120_000
MIN_DISTANCE = 0.003
LOWER_BOUND = 0.0
UPPER_BOUND = 0.999999
XI_STANDARDIZED = 0.01
KAPPA = 2.0

EXPECTED_DIMS = {1: 2, 2: 2, 3: 3, 4: 4, 5: 4, 6: 5, 7: 6, 8: 8}


def load_cumulative_data(path: Path):
    """Read the eight cumulative function tables from the Module 18.1 notebook."""
    if not path.exists():
        raise FileNotFoundError(
            f"Cannot find {path.name}. Keep this script in the same folder as "
            "'Module_18.1_Notebook(1).ipynb'."
        )

    with path.open("r", encoding="utf-8") as f:
        notebook = json.load(f)

    markdown = "\n".join(
        "".join(cell.get("source", []))
        for cell in notebook.get("cells", [])
        if cell.get("cell_type") == "markdown"
    )

    section_pattern = (
        r"^###\s+\*\*Function\s+(\d+)\s+—.*?\n"
        r"(.*?)(?=^###\s+\*\*Function\s+|\Z)"
    )
    row_pattern = (
        r"^\|\s*\d+\s*\|\s*`\[([^]]+)\]`\s*\|\s*`([^`]+)`\s*\|"
    )

    sections = re.findall(section_pattern, markdown, flags=re.MULTILINE | re.DOTALL)
    data = {}

    for function_text, section in sections:
        function_id = int(function_text)
        rows = re.findall(row_pattern, section, flags=re.MULTILINE)
        X_rows, y_rows = [], []

        for input_text, output_text in rows:
            x = np.fromstring(input_text, sep=",")
            try:
                y = float(output_text.strip())
            except ValueError as exc:
                raise ValueError(
                    f"Could not parse output for Function {function_id}: {output_text}"
                ) from exc

            if x.size != EXPECTED_DIMS[function_id]:
                raise ValueError(
                    f"Function {function_id}: expected {EXPECTED_DIMS[function_id]} "
                    f"dimensions, found {x.size}."
                )
            if not np.all(np.isfinite(x)) or not np.isfinite(y):
                raise ValueError(f"Non-finite data found in Function {function_id}.")
            if np.any(x < LOWER_BOUND) or np.any(x >= 1.0):
                raise ValueError(
                    f"Function {function_id} contains an input outside [0, 1)."
                )

            X_rows.append(x)
            y_rows.append(y)

        if X_rows:
            data[function_id] = (np.vstack(X_rows), np.asarray(y_rows, dtype=float))

    missing = sorted(set(EXPECTED_DIMS) - set(data))
    if missing:
        raise ValueError(f"Missing cumulative function tables: {missing}")

    return data


def fit_gp(X: np.ndarray, y: np.ndarray, function_id: int):
    """Fit the same Matérn-5/2 GP family used in the preceding module scripts."""
    kernel = (
        ConstantKernel(1.0, (1e-3, 1e3))
        * Matern(length_scale=np.ones(X.shape[1]), nu=2.5)
    )
    gp = GaussianProcessRegressor(
        kernel=kernel,
        alpha=1e-8,
        normalize_y=True,
        n_restarts_optimizer=2,
        random_state=RANDOM_SEED + function_id,
    )
    gp.fit(X, y)
    return gp


def acquisition_score(strategy: str, mu: np.ndarray, sigma: np.ndarray,
                      y_mean: float, y_std: float, best_y: float):
    """Calculate PI, EI, or UCB in standardised objective space."""
    safe_std = max(float(y_std), 1e-12)
    mu_z = (mu - y_mean) / safe_std
    sigma_z = sigma / safe_std
    best_z = (best_y - y_mean) / safe_std

    valid = sigma_z > 1e-12
    score = np.zeros_like(mu_z)

    if strategy == "PI":
        z = np.zeros_like(mu_z)
        z[valid] = (
            mu_z[valid] - best_z - XI_STANDARDIZED
        ) / sigma_z[valid]
        score[valid] = norm.cdf(z[valid])

    elif strategy == "EI":
        improvement = mu_z - best_z - XI_STANDARDIZED
        z = np.zeros_like(mu_z)
        z[valid] = improvement[valid] / sigma_z[valid]
        score[valid] = (
            improvement[valid] * norm.cdf(z[valid])
            + sigma_z[valid] * norm.pdf(z[valid])
        )
        score[~valid] = np.maximum(improvement[~valid], 0.0)

    elif strategy == "UCB":
        score = mu_z + KAPPA * sigma_z

    else:
        raise ValueError(f"Unknown acquisition strategy: {strategy}")

    return score


def recommend_for_function(data, function_id: int, strategy: str):
    X, y = data[function_id]
    rng = np.random.default_rng(RANDOM_SEED + function_id)

    candidates = rng.uniform(
        LOWER_BOUND, UPPER_BOUND,
        size=(N_CANDIDATES, X.shape[1])
    )

    # Avoid selecting a point too close to an existing observation.
    nearest_distance = cdist(candidates, X).min(axis=1)
    eligible = nearest_distance >= MIN_DISTANCE
    if not np.any(eligible):
        raise RuntimeError(f"No eligible candidates for Function {function_id}.")

    candidates = candidates[eligible]
    gp = fit_gp(X, y, function_id)
    mu, sigma = gp.predict(candidates, return_std=True)

    y_mean = float(np.mean(y))
    y_std = float(np.std(y))
    scores = acquisition_score(strategy, mu, sigma, y_mean, y_std, float(np.max(y)))

    best_index = int(np.argmax(scores))
    best_x = candidates[best_index]
    best_mu = float(mu[best_index])
    best_sigma = float(sigma[best_index])
    best_score = float(scores[best_index])

    return {
        "function_id": function_id,
        "strategy": strategy,
        "input": best_x,
        "input_string": "-".join(f"{v:.6f}" for v in best_x),
        "predicted_mean": best_mu,
        "predictive_std": best_sigma,
        "acquisition_score": best_score,
        "best_observed": float(np.max(y)),
        "observations": int(len(y)),
        "kernel": str(gp.kernel_),
    }


def main():
    data = load_cumulative_data(DATA_FILE)
    print("=" * 78)
    print(f"CAPSTONE 19.1 — GP + {STRATEGY} candidate generation")
    print(f"Cumulative source: {DATA_FILE.name}")
    print("Training data: original observations + actual Weeks 1–7 outputs")
    print("Bounds: [0.000000, 0.999999] | Minimum distance: 0.003")
    print(f"Random seed: {RANDOM_SEED} | Candidate pool: {N_CANDIDATES:,}")
    print("=" * 78)

    for function_id in TARGET_FUNCTIONS:
        result = recommend_for_function(data, function_id, STRATEGY)
        print(f"\nFunction {function_id} — {STRATEGY}")
        print(f"  Training observations : {result['observations']}")
        print(f"  Recommended input     : {result['input_string']}")
        print(f"  Predicted mean        : {result['predicted_mean']:.12g}")
        print(f"  Predictive std        : {result['predictive_std']:.12g}")
        print(f"  Acquisition score     : {result['acquisition_score']:.12g}")
        print(f"  Best observed output  : {result['best_observed']:.12g}")
        print(f"  Fitted GP kernel      : {result['kernel']}")

    print("\nPortal format: copy only the six-decimal, hyphen-separated input string.")
    print("These are model-generated recommendations, not guaranteed global optima.")


if __name__ == "__main__":
    main()
