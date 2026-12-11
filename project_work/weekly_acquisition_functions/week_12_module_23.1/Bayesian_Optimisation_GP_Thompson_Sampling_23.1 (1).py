import re
import ast
import warnings
import numpy as np
import pandas as pd

from pathlib import Path
from scipy.stats import norm
from scipy.special import log_ndtr
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern
from sklearn.exceptions import ConvergenceWarning

# ------------------------------------------------------------
# Module 23.1 — Shared modelling configuration
# ------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "Capstone_22.1_Week_11_Cumulative_Dataset.txt"

BOUNDS_LOW = 0.0
BOUNDS_HIGH = 0.999999
N_CANDIDATES = 120_000
MIN_DISTANCE = 0.003
XI = 0.01
BASE_SEED = 2001

def load_cumulative_data():
    """Parse the cumulative Markdown dataset, retaining original and weekly rows."""
    source = DATA_FILE.read_text(encoding="utf-8")
    sections = re.split(r"### \*\*Function (\d+) —", source)
    data = {}
    for i in range(1, len(sections), 2):
        function_id = int(sections[i])
        body = sections[i + 1]
        rows = []
        for line in body.splitlines():
            match = re.match(r"\|\s*\d+\s*\|\s*`(\[[^`]+\])`\s*\|\s*`([^`]+)`\s*\|", line)
            if match:
                x = np.asarray(ast.literal_eval(match.group(1)), dtype=float)
                y = float(match.group(2))
                rows.append((x, y))
        if rows:
            data[function_id] = rows
    return data

def fit_gp(X, y, seed):
    """Fit the same Matérn 5/2 Gaussian Process used for Module 23.1."""
    dimensions = X.shape[1]
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * Matern(
        length_scale=np.ones(dimensions),
        length_scale_bounds=(1e-2, 1e2),
        nu=2.5
    )
    gp = GaussianProcessRegressor(
        kernel=kernel,
        alpha=1e-8,
        normalize_y=True,
        n_restarts_optimizer=2,
        random_state=seed
    )
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        gp.fit(X, y)
    convergence_messages = [
        str(w.message) for w in caught
        if issubclass(w.category, ConvergenceWarning)
    ]
    return gp, convergence_messages

def make_candidate_pool(X, function_id):
    """Generate the reproducible 120,000-point pool and apply the distance rule."""
    seed = BASE_SEED + function_id
    rng = np.random.default_rng(seed)
    candidates = rng.uniform(
        BOUNDS_LOW, BOUNDS_HIGH,
        size=(N_CANDIDATES, X.shape[1])
    )

    # Chunked calculation avoids allocating the full 120,000 x N x D tensor.
    nearest_distances = np.full(len(candidates), np.inf)
    chunk_size = 5000
    for start in range(0, len(candidates), chunk_size):
        stop = min(start + chunk_size, len(candidates))
        differences = candidates[start:stop, None, :] - X[None, :, :]
        nearest_distances[start:stop] = np.sqrt(
            np.sum(differences * differences, axis=2)
        ).min(axis=1)

    valid = nearest_distances >= MIN_DISTANCE
    return candidates[valid], nearest_distances[valid], rng

def portal_format(x):
    """Format a portal input to six decimals, hyphen-separated."""
    rounded = np.round(x, 6)
    if np.any(rounded < 0.0) or np.any(rounded >= 1.0):
        raise ValueError("Rounded candidate is outside the permitted [0, 1) range.")
    return "-".join(f"{value:.6f}" for value in rounded)

def verify_rounded_distance(X, x):
    rounded = np.round(x, 6)
    distance = float(np.min(np.linalg.norm(X - rounded, axis=1)))
    if distance < MIN_DISTANCE:
        raise RuntimeError(
            f"Six-decimal rounding violates the minimum-distance constraint: {distance:.8f}"
        )
    return distance


# ------------------------------------------------------------
# Module 23.1 — Thompson Sampling
# Assigned functions: F1, F3 and F6
# ------------------------------------------------------------
FUNCTION_IDS = [1, 3, 6]
TS_MAX_SAMPLE_CANDIDATES = 700

def main():
    data = load_cumulative_data()
    results = []

    for function_id in FUNCTION_IDS:
        if function_id not in data:
            raise ValueError(f"F{function_id} is missing from the cumulative dataset.")

        rows = data[function_id]
        X = np.vstack([row[0] for row in rows])
        y = np.asarray([row[1] for row in rows], dtype=float)

        seed = BASE_SEED + function_id
        gp, convergence_messages = fit_gp(X, y, seed)
        candidates, nearest_distances, rng = make_candidate_pool(X, function_id)

        if len(candidates) == 0:
            raise RuntimeError(f"F{function_id}: no feasible candidates remain.")

        # Thompson Sampling:
        # Draw one plausible objective-function realisation from the GP posterior.
        # As in the original Module 23.1 run, sample on a reproducible subset
        # of up to 700 feasible candidates to keep posterior sampling tractable.
        subset_size = min(TS_MAX_SAMPLE_CANDIDATES, len(candidates))
        sampled_indices = rng.choice(len(candidates), size=subset_size, replace=False)
        sampled_points = candidates[sampled_indices]

        posterior_draw = gp.sample_y(
            sampled_points,
            n_samples=1,
            random_state=seed + 100
        )[..., 0]

        selected_local_index = int(np.argmax(posterior_draw))
        selected_pool_index = int(sampled_indices[selected_local_index])
        selected = candidates[selected_pool_index]

        posterior_mean, posterior_sd = gp.predict(
            selected.reshape(1, -1), return_std=True
        )
        min_distance = verify_rounded_distance(X, selected)
        portal_input = portal_format(selected)

        results.append({
            "Function": f"F{function_id}",
            "Acquisition": "Thompson Sampling",
            "Portal input": portal_input,
            "Posterior sample value": float(posterior_draw[selected_local_index]),
            "Predicted mean": float(posterior_mean[0]),
            "Predictive std": float(posterior_sd[0]),
            "Min distance after rounding": min_distance,
            "Observations used": len(y),
            "Candidate subset size": subset_size,
            "Fitted kernel": str(gp.kernel_),
            "Convergence warnings": len(convergence_messages)
        })

        print(f"F{function_id} | Thompson Sampling | {portal_input}")
        if convergence_messages:
            print(f"  GP convergence warnings: {len(convergence_messages)}")

    output_file = BASE_DIR / "Module_23.1_Thompson_Sampling_Results.csv"
    pd.DataFrame(results).to_csv(output_file, index=False)
    print(f"\nSaved: {output_file.name}")

if __name__ == "__main__":
    main()
