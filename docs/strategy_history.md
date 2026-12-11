# Strategy History

## Overview

The strategy evolved from manually chosen heuristic queries to GP-guided Bayesian optimisation, then to function-specific acquisition choices as more observations accumulated. The project treated all eight objectives as maximisation problems. The number of dimensions, observed results and remaining evaluation budget informed which regions or functions received more exploration or refinement.

This timeline separates the strategy recorded for a week from the outcome observed after the portal returned its output. A new best following a query is evidence of an improved observation; by itself, it does not prove that the strategy or acquisition function caused the improvement.

## Week-by-week strategy record

| Week / module | Strategy recorded for each function |
|---|---|
| Week 1 — Module 12.1 | Heuristic selection. F1 and F5 used exploitation-oriented checks; F2 used a balanced approach; F3, F4, F6, F7 and F8 used exploratory checks. |
| Week 2 — Module 13.1 | Heuristic input selection, using the accumulated observations and manual reasoning; no acquisition-function script was used. |
| Week 3 — Module 14.1 | Heuristic input selection based on the accumulated observations; no acquisition-function script was used. |
| Week 4 — Module 15.1 | EI for F1–F8. This was the first documented GP acquisition-function submission. |
| Week 5 — Module 16.1 | PI for F1 and F2; UCB for F3 and F6; EI for F4, F5, F7 and F8. |
| Week 6 — Module 17.1 | EI for F1, F3, F4, F5 and F7; PI for F2; UCB for F6 and F8. |
| Week 7 — Module 18.1 | PI for F1 and F3; UCB for F2 and F6; EI for F4, F5, F7 and F8. |
| Week 8 — Module 19.1 | PI for F1, F3 and F8; EI for F2, F5 and F7; UCB for F4 and F6. The portal candidates were selected before the saved scripts were prepared, and the later rerun did not reproduce them exactly. |
| Week 9 — Module 20.1 | PI for F1 and F6; EI for F2, F4, F5 and F7; UCB for F3 and F8. The available rerun generated candidates but did not exactly reproduce the portal inputs. |
| Week 10 — Module 21.1 | The discussion included a provisional plan of PI for F1, F3 and F6; EI for F2, F4, F5 and F7; UCB for F8. The cumulative analysis does not confirm that allocation, and the available scripts did not reproduce the portal inputs. The labels are retained as provisional, not established script provenance. |
| Week 11 — Module 22.1 | PI for F1 and F6; EI for F2, F4, F5 and F7; UCB for F3 and F8. All eight candidates matched after a data-reading fix in the rerun. |
| Week 12 — Module 23.1 | Thompson Sampling for F1, F3 and F6; LogEI for F2, F4, F5 and F7; UCB for F8. Six comparisons were within 0.000001 in affected coordinates; the F6 Thompson candidate differed substantially, and the UCB F8 comparison was unavailable because the script was not present. |
| Week 13 — Module 24.1 | PI for F1; EI for F4 and F5; UCB for F2, F3, F6 and F8; LogEI for F7. All eight inputs matched at six-decimal precision in the recorded candidate-generation run; this was not a fresh rerun of the original scripts. |

Weeks 1–3 are recorded as heuristic input selection. Acquisition-function scripts begin in Week 4. The Week 10 allocation remains explicitly provisional because the available record does not establish which method generated each submitted input.

## Observed new bests by week

The following functions recorded a new cumulative best in each week's portal data. This is an outcome summary from the consolidated dataset, not a causal ranking of acquisition functions.

| Week | Functions with a new cumulative best |
|---|---|
| Week 1 | F3, F5, F6, F8 |
| Week 2 | F1, F2 |
| Week 3 | F4, F7 |
| Week 4 | F4, F5, F7, F8 |
| Week 5 | F1, F4 |
| Week 6 | F5, F6, F7 |
| Week 7 | F3, F5, F7 |
| Week 8 | F1, F5, F6, F7 |
| Week 9 | F1, F5, F7, F8 |
| Week 10 | F1, F5, F7, F8 |
| Week 11 | F4, F5, F7, F8 |
| Week 12 | F7, F8 |
| Week 13 | F3 |

## What changed over time

The first three weeks relied on manual inspection of observed inputs and outputs. Those heuristic choices established a baseline for reasoning about promising neighborhoods, but they did not use formal GP acquisition functions. From Week 4, GP-guided candidate generation provided a model-based way to choose queries. The acquisition method was subsequently varied by function rather than kept fixed across all eight objectives.

The record shows that progress was uneven across functions and weeks. Some functions established new bests early and later improved again; others changed little for long periods before a later improvement. The results support adapting decisions to the evidence and documenting unsuccessful or uncertain queries, while the limited sample prevents strong conclusions about the full function landscapes or universal superiority of any acquisition function.

## Reproduction notes

To reconstruct a historical candidate, use the supplied initial data and actual portal outputs only through the week before the target submission. Apply that target week's function-specific strategy and preserve the relevant script settings and random seed. Do not train an earlier rerun on later weeks' observations. Some saved scripts required data-loading adjustments; retain the original scripts and document any such change. The detailed exact/near/mismatch/unavailable comparison tracker is in [Project Work](../project_work/README.md), and the full observations are in [all_observations.csv](../data/cumulative/all_observations.csv).
