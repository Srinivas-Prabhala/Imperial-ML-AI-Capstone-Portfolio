# Imperial College – Machine Learning & Artificial Intelligence Capstone

### Bayesian Black-Box Optimisation (BBO) Project

**Author:** Srinivas Prabhala  
**Programme:** Imperial College Professional Certificate in Machine Learning and Artificial Intelligence  
**Year:** 2026

### 1. Project Overview

This repository presents my 13-week Black-Box Optimisation capstone project. I worked with eight synthetic objective functions, each with a different input dimensionality, and submitted one query per function each week through the course portal. The project records the supplied starting observations, weekly inputs and returned outputs, and the decisions made as the optimisation work progressed.

All eight functions were treated as maximisation problems: a higher output is better, including when the output is negative. The highest recorded value for a function is reported as its best observed result; it is not claimed to be the verified global maximum.

### 2. Project Objectives

The objectives of my project were to:

- Explore strategies for optimising unknown functions from limited input-output observations.
- Apply Gaussian Process (GP) models and acquisition functions where appropriate to the weekly task.
- Consider the balance between exploration and exploitation when selecting candidate inputs.
- Compare observed results across functions and weekly submissions.
- Document the methods, evidence, limitations and learning from the 13-week process.

### 3. Project Documentation

The repository is organised to make the project’s data, analysis, methods and results easy to follow.

- [Submission mapping](SUBMISSION_MAPPING.md) — the repository structure and contents.
- [Data guide](data/README.md) — how the initial and cumulative records are organised.
- [Initial observations by function](data/initial/initial_data_points_by_function.md) — supplied inputs, outputs and initial best observations.
- [Consolidated observations](data/cumulative/all_observations.csv) — machine-readable initial and weekly input-output records.
- [Weekly cumulative records](data/cumulative/) — Markdown snapshots through each submission week.
- [Dataset datasheet](docs/dataset_datasheet.md) — function descriptions, data history and limitations.
- [Model card](docs/model_card.md) — the optimisation workflow, intended use, evaluation and limitations.
- [Strategy history](docs/strategy_history.md) — how the query-selection approach changed over time.
- [Weekly analyses](docs/weekly_analysis/) — reflections and results for Modules 12.1–24.1.
- [Task 25.1 retrospective](docs/task_1_retrospective.md) — project reflection and progress chart.
- [Function-description source notebook](docs/function_descriptions_source.ipynb) — the supplied source material.
- [Project work and reproduction tracker](project_work/README.md) — function-by-week strategy records and historical candidate comparisons.
- [Weekly acquisition scripts](project_work/weekly_acquisition_functions/) — available scripts grouped by week and module.
- [Plot instructions](project_work/supporting/README.md) — how to regenerate the progress chart.
- [13-week progress chart](project_work/supporting/capstone-optimisation-progress-13-weeks.png).

### 4. Technical Approach

My query-selection approach developed as the project progressed. The early submissions used heuristic choices informed by the observations available at the time. From Week 4 (Module 15.1), I used GP-based acquisition methods to propose candidates, with function-specific choices recorded in the weekly materials.

The project includes scripts for acquisition methods such as Expected Improvement (EI), Probability of Improvement (PI), Upper Confidence Bound (UCB), LogEI and Thompson sampling. The function-by-week strategy record and reproduction tracker document how the available scripts compare with the historical portal inputs, including rounds where a rerun did not reproduce the submitted candidate exactly.

The course scenarios provide context for the functions, but the hidden functions’ actual mechanisms are unknown. My interpretations are therefore based on the recorded observations and are presented with that limitation in mind.

### 5. Reproducibility and Project Development

To set up the Python environment in VS Code on Windows, run these commands from the repository folder:

\`\`\`powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
\`\`\`

For historical candidate comparisons, start with the [project-work guide](project_work/README.md). It explains which cumulative data to use for each target week and records where available scripts need a data-reading adjustment or do not reproduce the submitted portal inputs. Use the cumulative history only through the week before the target submission when attempting to recreate that week’s candidate.

To regenerate the progress chart, follow the instructions in [project_work/supporting/README.md](project_work/supporting/README.md).

### 6. Project Status

The repository brings together the initial observations and 13 weekly submissions, the cumulative records, weekly analyses, optimisation scripts, and final project documentation. It provides a traceable account of my work from the initial data review through Week 13 (Module 24.1).

The recorded results describe performance on the observations collected during the project. They do not establish global optima, prove that a strategy caused an improvement, or show repeatability under controlled conditions.
