## Week 2 - Module 13.1 - Logistic Regression - Refining strategies for the black-box optimisation challenge - Section A - Submission


### 1. Strategy Evolution and Primary Drivers

> In this iteration, my strategy was guided by the results of the initial observations and the first round of submitted queries in Module 12.1. Rather than treating each new query independently, I considered the best observed output for each function and evaluated whether the previous submission had improved the result.

> In Week 2 (Module 13.1), the submitted queries established new best observed outputs for F1 and F2. For F3, F4, F5, F6, F7 and F8, the Week 2 outputs did not exceed the best results recorded in previous observations. These results reinforce the importance of evaluating each new submission against the best observed output to date, rather than assuming that every new query will improve performance.


### 2. Exploration versus Exploitation

> My approach balanced exploration and exploitation. Exploitation involves investigating regions associated with promising observed outputs, whereas exploration involves considering alternative regions that may contain better solutions.

> For functions that produced improved outputs in Module 12.1, I considered the potential value of refining promising input combinations. For functions that did not improve, I recognised the risk of repeatedly sampling a region that might not contain the best solution and considered alternative input combinations.

> The main trade-off was between using the information already available and exploring areas that had not been sufficiently investigated. Because each function has a limited number of observations and an unknown response surface, neither approach guarantees an improvement. My decisions therefore relied on the observed results rather than assuming that the global optimum was already known.

###  3. Influence of Previous Results and Participant Strategies

> The most direct influence on my decisions was the performance of the previous submissions. Comparing the initial best outputs with the Module 12.1 results helped me distinguish between successful and unsuccessful queries.

> This comparison reinforced the importance of evaluating each new result against the best output observed so far. Although the previous results provided useful guidance, a single query cannot establish the precise location of an optimum. I therefore treated the available evidence as a guide for the next iteration rather than a definitive description of each function. The accumulated observations will continue to inform subsequent decisions.

### 4. Limitations of Linear and Logistic Regression

> If I fitted a simple linear regression model to one of these functions, the assumption that the response changes linearly with the input variables might not hold. The black-box functions may contain nonlinear relationships and interactions between variables. These effects could be particularly difficult to represent in the higher-dimensional functions, where several input variables must be considered simultaneously.

> The limited number of observations relative to the number of input dimensions could also make reliable estimation difficult. If the outputs contain noise, the assumptions concerning the error structure would need to be examined.

> Logistic regression would present a different limitation because it predicts the probability of a categorical outcome rather than directly predicting a continuous output. It could be considered if the outputs were converted into categories, such as whether a query exceeded a defined performance threshold. However, this would discard some information about the magnitude of the original outputs.

### 5. Linear Regions and Potential Decision Boundaries

> Some regions of a response surface might appear approximately linear when only a small range of input values is considered. However, the available observations are insufficient to establish that any particular function has a genuinely linear response region or a clearly defined decision boundary.

> For a binary classification task, logistic regression could estimate the probability that an input combination belongs to a higher-performing category. Its effectiveness would depend on how well the relationship between the input variables and the category could be represented by the model. If the boundary were highly nonlinear, a simple logistic regression model might not classify the regions accurately.

> Consequently, linear and logistic regression could provide useful approximations, but their suitability would need to be evaluated against the observed data.

### 6. The Role of Interpretability

> Considering individual input variables is useful because it encourages a closer examination of how changes in the inputs might relate to the observed outputs. Comparing promising and less successful combinations can help identify patterns worth investigating.

> However, the effect of one variable cannot always be isolated when other variables change simultaneously. Interactions between variables may influence the output, particularly in the higher-dimensional functions. Therefore, I considered the complete input combination and its observed output rather than assuming that an individual variable was responsible for an improvement.

> Overall, interpretability provides a useful way to reason about the available evidence, but conclusions about individual feature effects would require further analysis. My next queries were selected using the observed results while recognising that additional evaluations would be necessary to identify better solutions with greater confidence.

---

## 7. Comparative performance and best-observed results

### Table A — Consolidated output history

All values are actual outputs returned by the portal. A higher output is better because each function is a maximisation problem.

| Function | Initial Best | Week 1 — 12.1 | Week 2 — 13.1 | Best Observed So Far | Source of Best |
|---|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `7.831503688340229e-16` | Week 2 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.027375645` | Week 1 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-4.025542282` | Initial |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1321.761858822` | Week 1 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.544254458` | Week 1 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.364968304` | Initial |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6093` | Week 1 |

### Table B — Cumulative comparison and weekly observation

This table keeps each submission's actual output in chronological order and states whether the latest submission established a new best. The “Observation” column compares the latest output against the best result available before that submission.

| Function | Initial Best | Week 1 Submission | Week 2 Submission | Observation after Week 2 |
|---|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | Week 2 established a new best. |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | Week 2 established a new best. |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | Week 1 remains the best. |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | Initial best remains the best. |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | Week 1 remains the best. |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | Week 1 remains the best. |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | Initial best remains the best. |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | Week 1 remains the best. |

### Table C — Detailed submission history

“Best before submission” is the best output known immediately before that week's query. “New best?” is assessed using maximisation: the submitted output must be higher than the previous best.

| Module / Week | Function | Submitted input | Actual output | Best before submission | New best? |
|---|---|---|---:|---:|---|
| 12.1 — Week 1 | F1 | `[0.73102400, 0.73300000]` | `7.709397205e-16` | `7.710875115e-16` | No |
| 12.1 — Week 1 | F2 | `[0.75000000, 0.90000000]` | `0.285861592` | `0.611205216` | No |
| 12.1 — Week 1 | F3 | `[0.50000000, 0.60000000, 0.35000000]` | `-0.027375645` | `-0.034835313` | Yes |
| 12.1 — Week 1 | F4 | `[0.58000000, 0.43000000, 0.42000000, 0.25000000]` | `-4.063231731` | `-4.025542282` | No |
| 12.1 — Week 1 | F5 | `[0.25000000, 0.85000000, 0.90000000, 0.90000000]` | `1321.761858822` | `1088.859618196` | Yes |
| 12.1 — Week 1 | F6 | `[0.70000000, 0.20000000, 0.75000000, 0.70000000, 0.10000000]` | `-0.544254458` | `-0.714264948` | Yes |
| 12.1 — Week 1 | F7 | `[0.10000000, 0.50000000, 0.25000000, 0.25000000, 0.45000000, 0.70000000]` | `1.308406238` | `1.364968304` | No |
| 12.1 — Week 1 | F8 | `[0.10000000, 0.10000000, 0.05000000, 0.05000000, 0.40000000, 0.80000000, 0.50000000, 0.90000000]` | `9.6093` | `9.598482003` | Yes |
| 13.1 — Week 2 | F1 | `0.731500-0.732500` | `7.831503688340229e-16` | `7.710875115e-16` | Yes |
| 13.1 — Week 2 | F2 | `0.702000-0.927000` | `0.6898318809204292` | `0.611205216` | Yes |
| 13.1 — Week 2 | F3 | `0.493000-0.612000-0.340000` | `-0.04203023683299714` | `-0.027375645` | No |
| 13.1 — Week 2 | F4 | `0.578000-0.429000-0.426000-0.249000` | `-4.029703746081889` | `-4.025542282` | No |
| 13.1 — Week 2 | F5 | `0.224000-0.846000-0.879000-0.879000` | `1086.8252773616248` | `1321.761858822` | No |
| 13.1 — Week 2 | F6 | `0.728000-0.155000-0.733000-0.694000-0.056000` | `-0.6064718141181631` | `-0.544254458` | No |
| 13.1 — Week 2 | F7 | `0.057000-0.492000-0.248000-0.218000-0.421000-0.731000` | `1.3602095790970847` | `1.364968304` | No |
| 13.1 — Week 2 | F8 | `0.056000-0.066000-0.023000-0.039000-0.404000-0.801000-0.488000-0.893000` | `9.5989221` | `9.6093` | No |

### Evaluation summary after Week 2

- **New bests in Week 2:** F1 and F2.
- **Best remains from Week 1:** F3, F5, F6 and F8.
- **Initial best remains:** F4 and F7.
- The weekly output history is retained even when a submission does not improve the best observed result. These observations guide the next query but do not prove that a global optimum has been found.

## Week 2 — Module 13.1 observations

> Week 2 established new best observed outputs for F1 and F2. The other six submissions did not exceed the best output already recorded for their functions. In particular, a lower output in a later week remains part of the submission history but does not replace the best-so-far result.

> The next query should be guided by the cumulative observations: retain or refine promising regions where outputs improve, and reconsider the search region when a submission fails to improve. This is a heuristic-based interpretation of the observed results; the records do not establish that a global optimum has been found.

## 4. Week 2 query-selection rationale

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

## 8. Final reflection 

### 1. Principles and heuristics used to select query points

> My initial query selection used a simple heuristic informed by the exploration–exploitation principle of Bayesian optimisation. I prioritised regions around the best observed inputs, while recognising that future rounds should use the returned outputs and uncertainty to guide subsequent queries.

> For F1, F3 and F4, I selected inputs close to the best observed points to investigate their immediate neighbourhoods. For F2, I explored a nearby region while retaining some similarity to the best observed input. For F5, the exceptionally high observed output made its associated region a promising candidate for further investigation.

> For F6, F7 and F8, I also selected nearby points, while recognising that the existing observations may not adequately describe the functions’ behaviour. In particular, the higher dimensionality of F7 and F8 makes it more difficult to infer promising regions from a limited number of observations.

### 2. Most challenging functions and additional information required

> F6 was challenging because all the initial observed outputs were negative, with a maximum observed output of approximately -0.714265. The Week 1 output improved to approximately -0.544254. This demonstrates that a better output can still be negative; the objective is to maximise the value, not necessarily to obtain a positive result.

> F8 was also challenging because it has eight input dimensions, making it difficult to determine how individual inputs or their interactions influence the output. More observations and feedback from previous queries help guide subsequent decisions. Understanding how outputs vary when inputs change would also be useful.

### 3. Adjustments for future rounds

> The Week 1 results improved the best observed outputs for F3, F5, F6 and F8, while F1, F2, F4 and F7 did not improve. In future rounds, I will use these results to guide the next query for each function. If a query improves the best observed output, I will consider investigating that region further. If it does not improve the result, I will review the accumulated observations and consider whether to refine the current region or explore more broadly.

> I will preserve all original observations and record each submitted input and returned output so that the strategy can be reviewed and adjusted as evidence accumulates. Overall, the approach is to balance exploitation of promising regions with exploration where uncertainty remains, adjusting decisions week by week.

## 6. Tracking rule for future weeks

> For each new submission: (1) retain the original dataset unchanged; (2) record the submitted query and its returned output; (3) append the new input–output pair to a working cumulative dataset only after the output is available; (4) update the best observed input/output only when the new output is higher; and (5) record the reason for the next query. Keep the submission history so earlier decisions are never lost.
