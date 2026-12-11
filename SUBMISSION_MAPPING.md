# Black-Box Optimisation Capstone — Repository Map

This is the simplified planned structure for the final submission. It uses the existing weekly Markdown analyses and cumulative data records. It does not require creating a new notebook for each week.

## Planned structure

```text
Imperial_BBO_Capstone_Submission/
├── README.md
├── SUBMISSION_MAPPING.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md
│   ├── initial/
│   │   └── initial_data_points_by_function.md
│   └── cumulative/
│       ├── all_observations.csv
│       ├── week_01_module_12.1/
│       │   └── <existing_week_01_cumulative_record>.md
│       ├── week_02_module_13.1/
│       │   └── <existing_week_02_cumulative_record>.md
│       ├── week_03_module_14.1/
│       │   └── <existing_week_03_cumulative_record>.md
│       ├── week_04_module_15.1/
│       │   └── <existing_week_04_cumulative_record>.md
│       ├── week_05_module_16.1/
│       │   └── <existing_week_05_cumulative_record>.md
│       ├── week_06_module_17.1/
│       │   └── <existing_week_06_cumulative_record>.md
│       ├── week_07_module_18.1/
│       │   └── <existing_week_07_cumulative_record>.md
│       ├── week_08_module_19.1/
│       │   └── <existing_week_08_cumulative_record>.md
│       ├── week_09_module_20.1/
│       │   └── <existing_week_09_cumulative_record>.md
│       ├── week_10_module_21.1/
│       │   └── <existing_week_10_cumulative_record>.md
│       ├── week_11_module_22.1/
│       │   └── <existing_week_11_cumulative_record>.md
│       ├── week_12_module_23.1/
│       │   └── <existing_week_12_cumulative_record>.md
│       └── week_13_module_24.1/
│           └── <existing_week_13_cumulative_record>.md
├── project_work/
│   ├── README.md
│   ├── weekly_acquisition_functions/
│   │   ├── week_04_module_15.1/
│   │   ├── week_05_module_16.1/
│   │   ├── week_06_module_17.1/
│   │   ├── week_07_module_18.1/
│   │   ├── week_08_module_19.1/
│   │   ├── week_09_module_20.1/
│   │   ├── week_10_module_21.1/
│   │   ├── week_11_module_22.1/
│   │   ├── week_12_module_23.1/
│   │   └── week_13_module_24.1/
│   └── supporting/
│       ├── README.md
│       ├── plot_capstone_progress.py
│       └── capstone-optimisation-progress-13-weeks.png
└── docs/
    ├── task_1_retrospective.md
    ├── dataset_datasheet.md
    ├── model_card.md
    ├── strategy_history.md
    ├── function_descriptions_source.ipynb
    ├── weekly_analysis/
    │   ├── week_01_module_12.1_analysis.md
    │   ├── ...
    │   └── week_13_module_24.1_analysis.md
    └── archive/
        └── earlier_datasheet_and_model_card_versions/
```

Use the existing cumulative-record and weekly-analysis filenames when placing the files; the names above indicate their locations, not a request to rename or duplicate them.

## What goes in each area

| Location | Contents |
|---|---|
| `README.md` | Public project introduction, setup, navigation, and links to the main deliverables. |
| `SUBMISSION_MAPPING.md` | This map, once approved and copied into the repository. |
| `requirements.txt` | Python packages needed for the supplied scripts and plot. |
| `data/README.md` | How the initial and weekly cumulative Markdown records are organised. |
| `data/initial/` | Initial input/output observations for F1–F8, with function descriptions, dimensions, tables and initial best-observed values. |
| `data/cumulative/all_observations.csv` | Consolidated, machine-readable initial observations and actual portal inputs/outputs across all weeks. This is stored once here and linked from `project_work/README.md`. |
| `data/cumulative/week_XX_module_YY.Y/` | The existing cumulative Markdown record for that week: initial observations plus actual portal inputs and outputs through that week. |
| `project_work/README.md` | Function-by-week strategy matrix, script comparison tracker, and instructions for reproducing a week’s candidates. It links to `../data/cumulative/all_observations.csv` and explains how to use only the data available through the week before the target submission. |
| `project_work/weekly_acquisition_functions/` | The available original acquisition-function scripts, grouped by week/module. Weeks 1–3 used heuristic input selection, so acquisition scripts begin at Week 4. |
| `project_work/supporting/README.md` | How to run the plotting script and where it saves the chart. |
| `project_work/supporting/plot_capstone_progress.py` | Script that creates the 13-week progress chart. |
| `project_work/supporting/capstone-optimisation-progress-13-weeks.png` | Chart of initial bests, weekly portal outputs and best observed results over time. |
| `docs/task_1_retrospective.md` | Task 25.1 reflection, with a relative link to the chart. |
| `docs/dataset_datasheet.md` | Final datasheet describing the functions, observations, data limitations and best observed results. |
| `docs/model_card.md` | Final model card describing the optimisation workflow, intended use, evaluation and limitations. |
| `docs/strategy_history.md` | Evidence-based account of the strategy changes over the project. |
| `docs/function_descriptions_source.ipynb` | Supplied function descriptions retained as a source reference. |
| `docs/weekly_analysis/` | The existing weekly analysis Markdown documents, one per week. Do not create duplicate notebooks for these records. |
| `docs/archive/` | Earlier datasheet/model-card versions, labelled as superseded. |

## Accuracy notes for the strategy tracker

The `project_work/README.md` tracker should distinguish exact matches, near-matches, non-matches and unavailable checks. In particular, it should say that the available scripts generate candidates, while noting where a script needed a data-reading fix or did not reproduce the historical portal input. It should not claim that every historical input was generated by its script.

- Weeks 4, 6 and 7: verified exact matches.
- Week 5: assigned inputs matched; the saved EI script has a data-file reference issue.
- Weeks 8 and 9: reruns produced candidates that did not exactly match the submitted inputs.
- Week 10: scripts ran but did not reproduce the submitted inputs; describe these as provisional, cumulative-data-informed candidates.
- Week 11: exact matches after a temporary data-reading fix.
- Week 12: six near-matches, a substantial Thompson Sampling mismatch for F6, and no UCB check for F8 because its script was unavailable.
- Week 13: eight exact matches at six-decimal precision in the recorded candidate-generation run.

For a historical rerun, use only the initial data and actual portal observations available through the week before the target submission, then use the function-specific strategy and scripts/settings recorded for the target week. For example, a Week 8 rerun uses the CSV rows for the initial data and Weeks 1–7, then the Week 8 function-by-function strategy and scripts. A Week 13 dataset is not a substitute for earlier snapshots because it includes later observations. The project-work README must identify each script’s actual data-reading requirements; do not imply a historical script reads the CSV unless it has been adapted and checked.

Keep the CSV and weekly Markdown records consistent. Validate the consolidated CSV against the weekly cumulative records before publishing it; the CSV complements the Markdown records and is not a duplicate file in `project_work/`.
