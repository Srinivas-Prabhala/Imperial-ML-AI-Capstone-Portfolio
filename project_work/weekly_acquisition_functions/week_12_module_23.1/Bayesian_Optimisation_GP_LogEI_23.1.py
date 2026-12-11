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
# Module 23.1 — Log Expected Improvement (LogEI)
# Assigned functions: F2, F4, F5 and F7
# ------------------------------------------------------------
FUNCTION_IDS = [2, 4, 5, 7]

def calculate_log_ei(mu, sigma, best_observed, xi=XI):
    """
    Calculate log(EI) using the same log-domain formulation used in the
    original Module 23.1 advanced run.

    Note: for extreme negative z values, floating-point cancellation can
    affect the tail calculation. The implementation is retained here so
    the documented script matches the submitted candidate-generation method.
    """
    sigma = np.maximum(sigma, 1e-12)
    improvement = mu - best_observed - xi
    z = improvement / sigma

    log_phi = -0.5 * z * z - 0.5 * np.log(2.0 * np.pi)
    log_Phi = log_ndtr(z)

    log_term = np.empty_like(z)
    positive = z >= 0.0
    negative = ~positive

    # For z >= 0, evaluate log(phi(z) + z * Phi(z)) with logaddexp.
    log_term[positive] = np.logaddexp(
        log_phi[positive],
        np.log(np.maximum(z[positive], 1e-300)) + log_Phi[positive]
    )

    # For z < 0, factor out phi(z).
    z_negative = z[negative]
    ratio = np.exp(np.clip(
        log_Phi[negative] - log_phi[negative],
        -745.0,
        700.0
    ))
    inside = 1.0 + z_negative * ratio
    inside = np.maximum(inside, 1e-300)
    log_term[negative] = log_phi[negative] + np.log(inside)

    return np.log(sigma) + log_term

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

        mu, sigma = gp.predict(candidates, return_std=True)
        log_ei = calculate_log_ei(mu, sigma, float(np.max(y)), XI)

        selected_index = int(np.nanargmax(log_ei))
        selected = candidates[selected_index]

        min_distance = verify_rounded_distance(X, selected)
        portal_input = portal_format(selected)

        results.append({
            "Function": f"F{function_id}",
            "Acquisition": "LogEI",
            "Portal input": portal_input,
            "Predicted mean": float(mu[selected_index]),
            "Predictive std": float(sigma[selected_index]),
            "LogEI score": float(log_ei[selected_index]),
            "Min distance after rounding": min_distance,
            "Observations used": len(y),
            "Fitted kernel": str(gp.kernel_),
            "Convergence warnings": len(convergence_messages)
        })

        print(f"F{function_id} | LogEI | {portal_input}")
        if convergence_messages:
            print(f"  GP convergence warnings: {len(convergence_messages)}")

    output_file = BASE_DIR / "Module_23.1_LogEI_Results.csv"
    pd.DataFrame(results).to_csv(output_file, index=False)
    print(f"\nSaved: {output_file.name}")

if __name__ == "__main__":
    main()
