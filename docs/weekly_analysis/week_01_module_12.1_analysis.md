# Capstone Module 12.1 - Bayesian Optimization — Week 1 Reference and Results


## 1. Week 1 submitted inputs and processed outputs

| Function | Week 1 submitted input | Week 1 output |
|---|---|---:|
| F1 | `[0.73102400, 0.73300000]` | `7.709397205e-16` |
| F2 | `[0.75000000, 0.90000000]` | `0.285861592` |
| F3 | `[0.50000000, 0.60000000, 0.35000000]` | `-0.027375645` |
| F4 | `[0.58000000, 0.43000000, 0.42000000, 0.25000000]` | `-4.063231731` |
| F5 | `[0.25000000, 0.85000000, 0.90000000, 0.90000000]` | `1321.761858822` |
| F6 | `[0.70000000, 0.20000000, 0.75000000, 0.70000000, 0.10000000]` | `-0.544254458` |
| F7 | `[0.10000000, 0.50000000, 0.25000000, 0.25000000, 0.45000000, 0.70000000]` | `1.308406238` |
| F8 | `[0.10000000, 0.10000000, 0.05000000, 0.05000000, 0.40000000, 0.80000000, 0.50000000, 0.90000000]` | `9.6093` |

## 2. Comparison: initial best observed output vs Week 1

| Function | Initial best observed input | Initial best output | Week 1 input | Week 1 output | Week 1 vs initial best | Best observed after Week 1 |
|---|---|---:|---|---:|---|---:|
| F1 | `[0.73102363, 0.73299988]` | `7.710875115e-16` | `[0.73102400, 0.73300000]` | `7.709397205e-16` | Approximately unchanged; slightly lower | `7.710875115e-16` |
| F2 | `[0.70263656, 0.92656420]` | `0.611205216` | `[0.75000000, 0.90000000]` | `0.285861592` | No improvement | `0.611205216` |
| F3 | `[0.49258141, 0.61159319, 0.34017639]` | `-0.034835313` | `[0.50000000, 0.60000000, 0.35000000]` | `-0.027375645` | Improved | `-0.027375645` |
| F4 | `[0.57776561, 0.42877174, 0.42582587, 0.24900741]` | `-4.025542282` | `[0.58000000, 0.43000000, 0.42000000, 0.25000000]` | `-4.063231731` | No improvement | `-4.025542282` |
| F5 | `[0.22418902, 0.84648049, 0.87948418, 0.87851568]` | `1088.859618196` | `[0.25000000, 0.85000000, 0.90000000, 0.90000000]` | `1321.761858822` | Improved | `1321.761858822` |
| F6 | `[0.72818610, 0.15469257, 0.73255167, 0.69399651, 0.05640131]` | `-0.714264948` | `[0.70000000, 0.20000000, 0.75000000, 0.70000000, 0.10000000]` | `-0.544254458` | Improved | `-0.544254458` |
| F7 | `[0.05789554, 0.49167222, 0.24742222, 0.21811844, 0.42042833, 0.73096984]` | `1.364968304` | `[0.10000000, 0.50000000, 0.25000000, 0.25000000, 0.45000000, 0.70000000]` | `1.308406238` | No improvement | `1.364968304` |
| F8 | `[0.05644741, 0.06595555, 0.02292868, 0.03878647, 0.40393544, 0.80105533, 0.48830701, 0.89308498]` | `9.598482003` | `[0.10000000, 0.10000000, 0.05000000, 0.05000000, 0.40000000, 0.80000000, 0.50000000, 0.90000000]` | `9.6093` | Improved | `9.6093` |

### Evaluation summary

- **Improved:** F3, F5, F6 and F8.
- **Did not improve the initial best:** F1, F2, F4 and F7. F1 is effectively unchanged at this scale; F2 shows the clearest drop from its initial best.
- The best observed value for each function is retained across rounds; a new query does not replace the historical best unless it produces a higher output.
- These results are evidence for adjusting the next queries, not proof that any global optimum has been found.

## 3. Week 1 query-selection rationale

| Function | Approach | Rationale |
|---|---|---|
| F1 | Exploitation | Query near the best observed input to test whether a small change improves the output. |
| F2 | Balanced | Explore a nearby region while retaining proximity to the best observed input. |
| F3 | Local exploration | Test a nearby point to investigate whether the best observed result can improve. |
| F4 | Local exploration | Refine around the best observed input; maximise the output even though it is negative. |
| F5 | Exploitation | Investigate the neighbourhood of the input associated with the exceptionally high observed output. |
| F6 | Local exploration | Test a nearby region because current observations do not establish whether better outputs exist elsewhere. |
| F7 | Local exploration | Investigate a nearby region while retaining similarity to the best observed input. |
| F8 | Local exploration | Test a nearby region, recognising that eight input dimensions make the search more challenging. |

## 4. Final reflection — Capstone 12.1

### 1. Principles and heuristics used to select query points

My initial query selection used a simple heuristic informed by the exploration–exploitation principle of Bayesian optimisation. I prioritised regions around the best observed inputs, while recognising that future rounds should use the returned outputs and uncertainty to guide subsequent queries.

For F1, F3 and F4, I selected inputs close to the best observed points to investigate their immediate neighbourhoods. For F2, I explored a nearby region while retaining some similarity to the best observed input. For F5, the exceptionally high observed output made its associated region a promising candidate for further investigation.

For F6, F7 and F8, I also selected nearby points, while recognising that the existing observations may not adequately describe the functions’ behaviour. In particular, the higher dimensionality of F7 and F8 makes it more difficult to infer promising regions from a limited number of observations.

### 2. Most challenging functions and additional information required

F6 was challenging because all the initial observed outputs were negative, with a maximum observed output of approximately -0.714265. The Week 1 output improved to approximately -0.544254. This demonstrates that a better output can still be negative; the objective is to maximise the value, not necessarily to obtain a positive result.

F8 was also challenging because it has eight input dimensions, making it difficult to determine how individual inputs or their interactions influence the output. More observations and feedback from previous queries help guide subsequent decisions. Understanding how outputs vary when inputs change would also be useful.

### 3. Adjustments for future rounds

The Week 1 results improved the best observed outputs for F3, F5, F6 and F8, while F1, F2, F4 and F7 did not improve. In future rounds, I will use these results to guide the next query for each function. If a query improves the best observed output, I will consider investigating that region further. If it does not improve the result, I will review the accumulated observations and consider whether to refine the current region or explore more broadly.

I will preserve all original observations and record each submitted input and returned output so that the strategy can be reviewed and adjusted as evidence accumulates. Overall, the approach is to balance exploitation of promising regions with exploration where uncertainty remains, adjusting decisions week by week.

## 5. Tracking rule for future weeks

For each new submission: (1) retain the original dataset unchanged; (2) record the submitted query and its returned output; (3) append the new input–output pair to a working cumulative dataset only after the output is available; (4) update the best observed input/output only when the new output is higher; and (5) record the reason for the next query. Keep the submission history so earlier decisions are never lost.
