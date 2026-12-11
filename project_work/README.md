# Weekly Acquisition Functions and Reproduction

This section records the function-specific strategy used in each submission week, the available acquisition scripts, and how to compare a rerun with the historical portal inputs. A script-generated candidate is a recommendation; it is not a guarantee of improvement or proof that it was the candidate originally submitted.

## Function-by-week strategy record

| Week / module | Strategy recorded for each function |
|---|---|
| Week 1 — 12.1 | Manual heuristic selection: F1 and F5 used exploitation-oriented checks; F2 used a balanced approach; F3, F4, F6, F7 and F8 used exploratory checks. |
| Week 2 — 13.1 | Heuristic input selection; no acquisition-function script was used. |
| Week 3 — 14.1 | Heuristic input selection; no acquisition-function script was used. |
| Week 4 — 15.1 | EI: F1–F8. |
| Week 5 — 16.1 | PI: F1, F2. UCB: F3, F6. EI: F4, F5, F7, F8. |
| Week 6 — 17.1 | EI: F1, F3, F4, F5, F7. PI: F2. UCB: F6, F8. |
| Week 7 — 18.1 | PI: F1, F3. UCB: F2, F6. EI: F4, F5, F7, F8. |
| Week 8 — 19.1 | PI: F1, F3, F8. EI: F2, F5, F7. UCB: F4, F6. The submitted candidates were strategy-guided choices made before the saved scripts were prepared. |
| Week 9 — 20.1 | PI: F1, F6. EI: F2, F4, F5, F7. UCB: F3, F8. |
| Week 10 — 21.1 | Provisional plan in the discussion: PI for F1, F3 and F6; EI for F2, F4, F5 and F7; UCB for F8. The cumulative analysis does not record a confirmed allocation, and the rerun did not reproduce the portal inputs. Treat these labels as provisional, not proof of script provenance. |
| Week 11 — 22.1 | PI: F1, F6. EI: F2, F4, F5, F7. UCB: F3, F8. |
| Week 12 — 23.1 | Thompson Sampling: F1, F3, F6. LogEI: F2, F4, F5, F7. UCB: F8. |
| Week 13 — 24.1 | PI: F1. EI: F4, F5. UCB: F2, F3, F6, F8. LogEI: F7. |

Weeks 1–3 used heuristic input selection; the function-level descriptions above for Week 1 come from the strategy snapshot. Week 10 is explicitly marked provisional because its cumulative analysis does not record the function-by-function allocation.

## Reproducing a historical submission

The consolidated observations are stored once in [`../data/cumulative/all_observations.csv`](../data/cumulative/all_observations.csv). The weekly Markdown records in the same folder preserve the human-readable history and should be used to cross-check the CSV.

For a target submission week:

1. Find the target week’s function-by-function strategy in the table above and the corresponding scripts in `weekly_acquisition_functions/week_XX_module_YY.Y/`.
2. Build the training data from the initial observations and actual portal outputs **through the previous week only**. Exclude the target week and all later observations.
3. For example, reproduce Week 8 using the initial observations plus Weeks 1–7, then apply the Week 8 strategy and scripts. Do not use the final Week 13 dataset as Week 8 training data.
4. Preserve the script’s model, kernel, acquisition parameters, random seed, candidate pool and input constraints. Record any change needed to run it.
5. Format generated candidates to six decimal places and compare them with the historical portal inputs. Record whether each is an exact match, a near-match, a mismatch or could not be checked.

Some saved scripts read a particular notebook or Markdown file rather than the consolidated CSV. The CSV is provided as the common machine-readable record, but it does not automatically make every historical script CSV-compatible. Check each script’s data loader and path; if adapting it to read the CSV, preserve the original and document the data-loading change without changing the acquisition settings.

## Historical reproduction tracker

Across the completed checks, the available acquisition scripts ran and generated candidate inputs. This tracker compares those candidates with the historical portal choices. A different candidate is a reproduction difference, not evidence that the acquisition function failed; several rounds also reproduced the historical inputs exactly. Some saved scripts need a data-path or data-reading adjustment, as noted below.

| Week / module | Rerun comparison | Notes |
|---|---|---|
| Week 1 — 12.1 | Manual heuristic; no acquisition-script rerun. | Initial strategy was based on inspecting the supplied observations. |
| Week 2 — 13.1 | Manual heuristic; no acquisition-script rerun. | No acquisition script was used. |
| Week 3 — 14.1 | Manual heuristic; no acquisition-script rerun. | No acquisition script was used. |
| Week 4 — 15.1 | **All 8 inputs reproduced exactly.** | EI reproduced the historical inputs at six-decimal portal precision. |
| Week 5 — 16.1 | **Assigned inputs reproduced in the checks.** | PI and UCB reproduced their assigned inputs; EI reproduced its four assigned inputs when run on Week 4 data. The saved EI file’s data reference needs correction for clean standalone Week 5 use. |
| Week 6 — 17.1 | **All 8 inputs reproduced exactly.** | EI, PI and UCB reproduced the historical inputs. |
| Week 7 — 18.1 | **All 8 inputs reproduced exactly.** | Confirmed by rerunning the same code from the Module 18.1 discussion. |
| Week 8 — 19.1 | **Candidate inputs generated; none matched exactly.** | The rerun used data through Week 7. The portal candidates had been selected before the saved scripts were prepared. |
| Week 9 — 20.1 | **Candidate inputs generated; none matched exactly.** | EI and UCB needed a temporary data-reading fix to run. |
| Week 10 — 21.1 | **Candidate inputs generated; historical inputs did not match.** | Treat the submitted points as provisional, cumulative-data-informed choices; do not attribute them to the scripts. |
| Week 11 — 22.1 | **All 8 inputs reproduced after a data-reading fix.** | The saved scripts need that fix to read the cumulative data. |
| Week 12 — 23.1 | **Six close matches; one different candidate; one comparison unavailable.** | LogEI F2/F4/F5/F7 and Thompson Sampling F1/F3 were within 0.000001 in affected coordinates. Thompson Sampling F6 differed substantially. UCB F8 could not be checked because its script was unavailable. |
| Week 13 — 24.1 | **All 8 inputs matched at six-decimal precision in the recorded run.** | The saved candidate-generation record matched the historical inputs; that check did not freshly rerun the original scripts. |

These comparisons show both the reproducibility of the workflow and where candidate selection was sensitive to the script version, data source or settings. The portal supplies the actual objective outputs; the acquisition scripts propose inputs for evaluation.

## Related files

- Cumulative data: [`../data/cumulative/`](../data/cumulative/)
- Weekly analysis notes: [`../docs/weekly_analysis/`](../docs/weekly_analysis/)
- Progress plot and instructions: [`supporting/README.md`](supporting/README.md)
- Progress chart: [`supporting/capstone-optimisation-progress-13-weeks.png`](supporting/capstone-optimisation-progress-13-weeks.png)
