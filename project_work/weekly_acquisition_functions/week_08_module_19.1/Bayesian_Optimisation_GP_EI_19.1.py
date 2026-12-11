STRATEGY = 'EI'
TARGET_FUNCTIONS = (2, 5, 7)

import json
import re
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import norm
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern

DATA_FILE = Path(__file__).with_name("Module_18.1_Notebook(1).ipynb")
RANDOM_SEED = 1901
N_CANDIDATES = 120_000
MIN_DISTANCE = 0.003
LOWER_BOUND, UPPER_BOUND = 0.0, 0.999999
XI_STANDARDIZED = 0.01
KAPPA = 2.0
EXPECTED_DIMS = {1: 2, 2: 2, 3: 3, 4: 4, 5: 4, 6: 5, 7: 6, 8: 8}


def load_cumulative_data(path):
    if not path.exists():
        raise FileNotFoundError(
            f"Place {path.name} in the same folder as this script."
        )
    with path.open("r", encoding="utf-8") as f:
        notebook = json.load(f)
    markdown = "\\n".join(
        "".join(cell.get("source", []))
        for cell in notebook.get("cells", [])
        if cell.get("cell_type") == "markdown"
    )
    section_pattern = (
        r"^###\\s+\\*\\*Function\\s+(\\d+)\\s+—.*?\\n"
        r"(.*?)(?=^###\\s+\\*\\*Function\\s+|\\Z)"
    )
    row_pattern = r"^\\|\\s*\\d+\\s*\\|\\s*`\\[([^]]+)\\]`\\s*\\|\\s*`([^`]+)`\\s*\\|"
    sections = re.findall(section_pattern, markdown, flags=re.MULTILINE | re.DOTALL)
    data = {}
    for function_text, section in sections:
        fid = int(function_text)
        xs, ys = [], []
        for input_text, output_text in re.findall(row_pattern, section, flags=re.MULTILINE):
            x = np.fromstring(input_text, sep=",")
            y = float(output_text.strip())
            if x.size != EXPECTED_DIMS[fid]:
                raise ValueError(f"Function {fid}: unexpected input dimension {x.size}.")
            if not np.all(np.isfinite(x)) or not np.isfinite(y):
                raise ValueError(f"Function {fid}: non-finite value in dataset.")
            if np.any(x < LOWER_BOUND) or np.any(x >= 1.0):
                raise ValueError(f"Function {fid}: input outside [0, 1).")
            xs.append(x)
            ys.append(y)
        if xs:
            data[fid] = (np.vstack(xs), np.asarray(ys, dtype=float))
    missing = sorted(set(EXPECTED_DIMS) - set(data))
    if missing:
        raise ValueError(f"Could not locate cumulative tables for functions: {missing}")
    return data


def fit_gp(X, y, function_id):
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * Matern(
        length_scale=np.ones(X.shape[1]), nu=2.5
    )
    gp = GaussianProcessRegressor(
        kernel=kernel, alpha=1e-8, normalize_y=True,
        n_restarts_optimizer=2, random_state=RANDOM_SEED + function_id
    )
    gp.fit(X, y)
    return gp


def acquisition_score(strategy, mu, sigma, y_mean, y_std, best_y):
    scale = max(float(y_std), 1e-12)
    mu_z = (mu - y_mean) / scale
    sigma_z = sigma / scale
    best_z = (best_y - y_mean) / scale
    valid = sigma_z > 1e-12
    score = np.zeros_like(mu_z)

    if strategy == "PI":
        z = np.zeros_like(mu_z)
        z[valid] = (mu_z[valid] - best_z - XI_STANDARDIZED) / sigma_z[valid]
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
        raise ValueError(f"Unknown strategy: {strategy}")
    return score


def recommend(data, function_id, strategy):
    X, y = data[function_id]
    rng = np.random.default_rng(RANDOM_SEED + function_id)
    candidates = rng.uniform(
        LOWER_BOUND, UPPER_BOUND, size=(N_CANDIDATES, X.shape[1])
    )
    eligible = cdist(candidates, X).min(axis=1) >= MIN_DISTANCE
    candidates = candidates[eligible]
    if not len(candidates):
        raise RuntimeError(f"No eligible candidates for Function {function_id}.")

    gp = fit_gp(X, y, function_id)
    mu, sigma = gp.predict(candidates, return_std=True)
    scores = acquisition_score(
        strategy, mu, sigma, float(np.mean(y)), float(np.std(y)), float(np.max(y))
    )
    i = int(np.argmax(scores))
    return {
        "input": "-".join(f"{v:.6f}" for v in candidates[i]),
        "mean": float(mu[i]),
        "std": float(sigma[i]),
        "score": float(scores[i]),
        "best": float(np.max(y)),
        "n": len(y),
        "kernel": str(gp.kernel_),
    }


def main():
    data = load_cumulative_data(DATA_FILE)
    print(f"CAPSTONE 19.1 — GP + {STRATEGY}")
    print(f"Dataset: {DATA_FILE.name} (cumulative original + Weeks 1–7)")
    print(f"Candidate pool: {N_CANDIDATES:,}; seed: {RANDOM_SEED}")
    print("Bounds: [0.000000, 0.999999]; minimum distance: 0.003")
    for fid in TARGET_FUNCTIONS:
        r = recommend(data, fid, STRATEGY)
        print(f"\\nFunction {fid} — {STRATEGY}")
        print(f"  Observations       : {r['n']}")
        print(f"  Recommended input : {r['input']}")
        print(f"  Predicted mean    : {r['mean']:.12g}")
        print(f"  Predictive std    : {r['std']:.12g}")
        print(f"  Acquisition score : {r['score']:.12g}")
        print(f"  Best observed     : {r['best']:.12g}")
        print(f"  Fitted kernel     : {r['kernel']}")
    print("\\nCopy only the six-decimal, hyphen-separated input string.")
    print("Recommendations are not guaranteed global optima.")


if __name__ == "__main__":
    main()
