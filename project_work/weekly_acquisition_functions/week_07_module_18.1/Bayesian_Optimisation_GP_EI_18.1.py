"""Reusable Gaussian Process optimiser for Imperial BBO capstone Module 18.1.
Acquisition function: EI
Targets: F4, F5, F7, F8.

Keep this script in the same folder as:
    Capstone_17.1_Week_6_Cumulative_Dataset.md

Dependencies: numpy, scipy, scikit-learn
Run: python Bayesian_Optimisation_GP_EI_18.1.py

The script uses all original observations and all actual submissions through Week 7.
It proposes candidates only; it does not guarantee an improvement.
"""
from pathlib import Path
import re, warnings
import numpy as np
from scipy.stats import norm
from scipy.spatial.distance import cdist
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, ConstantKernel

LOWER, UPPER = 0.0, 0.999999
CANDIDATE_COUNT = 120000
RANDOM_SEED = 1801
MIN_DISTANCE = 0.003
XI_STANDARDIZED = 0.01
KAPPA = 2.0
DATA_FILE = Path(__file__).with_name("Capstone_17.1_Week_6_Cumulative_Dataset.md")

def load_dataset(path):
    """Load every original and weekly observation from the cumulative Markdown tables."""
    source = Path(path).read_text(encoding="utf-8")
    dataset = {}
    sections = re.finditer(
        r"^### \*\*Function (\d+) — .*?\n(.*?)(?=^### \*\*Function |\Z)",
        source, flags=re.M | re.S
    )
    for section in sections:
        fid = int(section.group(1))
        xs, ys = [], []
        for line in section.group(2).splitlines():
            m = re.match(r"\|\s*\d+\s*\|\s*`\[([^]]+)\]`\s*\|\s*`([^`]+)`\s*\|", line)
            if m:
                x = [float(v.strip()) for v in m.group(1).split(",")]
                y = float(m.group(2))
                if not all(LOWER <= v < 1.0 for v in x):
                    raise ValueError(f"Function {fid}: input outside [0, 1).")
                xs.append(x)
                ys.append(y)
        if xs:
            X, y = np.asarray(xs, float), np.asarray(ys, float)
            if not np.isfinite(X).all() or not np.isfinite(y).all():
                raise ValueError(f"Non-finite data in Function {fid}.")
            if X.shape[1] != fid + 1:
                # Function 1 and 2 are both 2D; dimension is read from the data, not the ID.
                pass
            dataset[fid] = (X, y)
    if set(dataset) != set(range(1, 9)):
        raise ValueError(f"Expected functions 1–8; found {sorted(dataset)}.")
    return dataset

def fit_gp(fid, X, y):
    """Fit the established Matérn-5/2 Gaussian Process surrogate."""
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * Matern(
        length_scale=np.ones(X.shape[1]),
        length_scale_bounds=(1e-2, 10.0), nu=2.5
    )
    gp = GaussianProcessRegressor(
        kernel=kernel, alpha=1e-8, normalize_y=True,
        n_restarts_optimizer=2, random_state=RANDOM_SEED + fid
    )
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        gp.fit(X, y)
    return gp

def candidate_pool(fid, X):
    """Generate a reproducible global candidate pool within the portal bounds."""
    rng = np.random.default_rng(RANDOM_SEED + fid)
    return rng.uniform(LOWER, UPPER, (CANDIDATE_COUNT, X.shape[1]))

def standardise_posterior(mean, std, y):
    """Put acquisition calculations on a comparable scale for each objective."""
    scale = float(np.std(y, ddof=0))
    if not np.isfinite(scale) or scale < 1e-15:
        scale = 1.0
    mu_z = (mean - float(np.mean(y))) / scale
    sd_z = std / scale
    best_z = (float(np.max(y)) - float(np.mean(y))) / scale
    return mu_z, sd_z, best_z, mean, std

TARGET_FUNCTIONS = (4, 5, 7, 8)

def choose(fid, X, y):
    gp = fit_gp(fid, X, y)
    candidates = candidate_pool(fid, X)
    mean, std = gp.predict(candidates, return_std=True)
    mu_z, sd_z, best_z, _, _ = standardise_posterior(mean, std, y)
    improvement = mu_z - best_z - XI_STANDARDIZED
    z = np.divide(improvement, sd_z, out=np.zeros_like(improvement), where=sd_z > 1e-12)
    score = improvement * norm.cdf(z) + sd_z * norm.pdf(z)
    score[sd_z <= 1e-12] = 0.0
    nearest = cdist(candidates, X).min(axis=1)
    score[nearest < MIN_DISTANCE] = -np.inf
    idx = int(np.argmax(score))
    if not np.isfinite(score[idx]):
        raise RuntimeError(f"No valid candidate for F{fid}.")
    return candidates[idx], float(mean[idx]), float(std[idx]), float(score[idx]), gp.kernel_

def main():
    data = load_dataset(DATA_FILE)
    print("MODULE 18.1 — GP + EI candidate recommendations")
    print("Training data: all original observations and Weeks 1–6 (Module 17.1).")
    print("All objectives maximised; candidates are proposals, not guaranteed improvements.")
    for fid in TARGET_FUNCTIONS:
        X, y = data[fid]
        point, mu, sd, score, kernel = choose(fid, X, y)
        print(f"\nFunction {fid} ({X.shape[1]} dimensions; {len(y)} observations)")
        print("  Portal input:", "-".join(f"{v:.6f}" for v in point))
        print(f"  Best observed output: {np.max(y):.12g}")
        print(f"  GP predicted mean: {mu:.8g} | predictive SD: {sd:.8g}")
        print(f"  EI acquisition score (standardised): {score:.8g}")
        print(f"  Fitted kernel: {kernel}")

if __name__ == "__main__":
    main()
