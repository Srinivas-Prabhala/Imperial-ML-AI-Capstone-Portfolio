# Model Card — Black-Box Optimisation Workflow

## Summary

This project documents a thirteen-week black-box optimisation (BBO) exercise over eight unknown functions with input dimensionalities from two to eight. The goal for every function was to maximise the scalar output returned by the course portal, using a limited number of evaluations. The work is an educational record of query selection, surrogate-guided optimisation, and iterative decision-making. It is not a deployed predictive product.

## System description

The workflow began with inspection of supplied input/output observations and heuristic selection for Weeks 1–3. From Week 4 (Module 15.1), Gaussian Process (GP) surrogate models and acquisition functions were used to propose candidates. Strategies were allocated by function and week rather than applying one acquisition policy uniformly. The documented methods include Expected Improvement (EI), Probability of Improvement (PI), Upper Confidence Bound (UCB), LogEI and Thompson Sampling.

The GP surrogate estimates a function's output from observed points and represents uncertainty between them. An acquisition function uses those estimates to rank possible next inputs, balancing exploration of uncertain regions with exploitation of regions predicted to perform well. The portal, not the surrogate, supplies the observed objective output. The scripts propose evaluations; they do not guarantee improvement.

## Data

The records contain 175 supplied initial observations and 104 actual portal evaluations across thirteen weeks, or 279 observations in total. Inputs are grouped by function and paired with scalar outputs. The initial tables are in data/initial/Initial_data_points_by_function.md; the cumulative, machine-readable record is data/cumulative/all_observations.csv. Weekly cumulative Markdown records preserve the history at each stage.

The course-provided scenarios give illustrative context for the functions. The hidden benchmark's true mechanisms are unknown, and the scenario text should not be treated as verified causal or scientific descriptions of the functions.

## Intended use

This workflow and its records are intended for:

- Reviewing the decisions and observed results in this specific capstone.
- Demonstrating how GP-based Bayesian optimisation can guide expensive or limited-budget experiments.
- Reconstructing historical candidate generation when the appropriate prior-week data, strategy, scripts and settings are available.
- Serving as an educational reference for experiment tracking and careful interpretation of black-box optimisation results.

The scripts should be used with the data available before the target submission week. For example, a Week 8 historical rerun should use the initial observations and portal outputs through Week 7, then apply the recorded Week 8 strategy. The final Week 13 dataset must not be used to reproduce an earlier decision because it includes later outcomes. See project_work/README.md for the function-by-week strategy matrix and rerun tracker.

## Evaluation and recorded performance

Performance is evaluated using the actual portal output for each submitted input and the best observed output per function. All objectives are maximised. The best observed point is a sample result, not proof of a global optimum. Output scales differ by function, so cross-function score comparisons are not meaningful.

The historical script checks produced exact matches for several weeks, near matches or mismatches for others, and include some checks requiring data-loading adjustments. Week 10 scripts did not reproduce the portal inputs, so those inputs are described as provisional cumulative-data-informed candidates rather than attributed to those scripts. Week 12 had six close matches, one substantial candidate difference, and one unavailable function/script comparison. Week 13 matched at six-decimal precision in the recorded candidate-generation run, which was not a fresh rerun of the original scripts. The detailed week-by-week tracker, including Week 5 and Week 11 data-reading caveats, is maintained in project_work/README.md.

## Limitations and risks

- **Limited coverage:** only thirteen new portal evaluations were available per function. The search space is especially sparse for the six- and eight-dimensional functions.
- **Unknown landscape:** sampled data cannot establish global optimality, modality, or reliable behavior in unobserved regions.
- **Uncertain noise:** repeat measurements were not collected as a controlled noise study, so the amount and structure of evaluation noise cannot be estimated robustly from this record.
- **Model sensitivity:** a GP may be poorly calibrated or miss structure when observations are sparse, scales differ, or interactions are complex. Acquisition proposals depend on kernels, hyperparameters, candidate generation, random seeds and data preprocessing.
- **Historical reproducibility:** some stored scripts needed data-reading corrections to run. Candidate mismatches are recorded transparently; they are not evidence that the acquisition function itself failed. Week 10 provenance remains unverified.
- **No external validation:** this is a synthetic/course benchmark. Results do not demonstrate performance or safety in a real operational setting.

## Responsible use

The project contains synthetic benchmark observations and does not describe decisions about real people. Applying Bayesian optimisation to consequential domains such as healthcare, finance, industrial operations or public services would require domain validation, appropriate safety constraints, human oversight, reproducibility checks and an assessment of downstream harms. A high benchmark score alone is not sufficient evidence for deployment.

## Maintenance and reproducibility

The environment dependencies are listed in requirements.txt. Historical scripts are retained under project_work/weekly_acquisition_functions/, and the plotting utility is in project_work/supporting/. Preserve original scripts when making any path or data-loader adjustment, record the adjustment, and compare generated inputs with the historical portal inputs at the recorded six-decimal precision. Keep the CSV consistent with the weekly cumulative Markdown records.
