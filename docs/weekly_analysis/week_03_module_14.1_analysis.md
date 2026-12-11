## Capstone Week 3 - 14.1 (Support Vector Machines): Refining your strategies for the black-box optimisation challenge - Section A


**1. How has my query strategy changed from earlier rounds?**
> My query strategy has evolved through comparing new observations with the cumulative results from previous rounds. Module 12.1 established new best results for Functions 3, 5, 6 and 8, while Module 13.1 established new best results for Functions 1 and 2. Although the outputs for Functions 4 and 7 improved between Modules 12.1 and 13.1, neither submission surpassed the previously recorded best for those functions.

> These observations highlight the importance of evaluating each query against the full history of results rather than only comparing consecutive submissions. My current approach uses heuristic reasoning informed by previous observations, rather than predictions from a trained model. I have not systematically tuned hyperparameters or implemented a formal acquisition function to select the queries.

**2. How do I balance exploration against exploitation?**
> My approach combines exploitation, by considering input regions associated with promising historical results, with exploration, by testing alternative combinations of input values.

> The results from Modules 12.1 and 13.1 demonstrate why both are important. Some submissions established new best results, while others did not surpass the best previously observed outputs. Therefore, relying exclusively on previously successful regions could limit opportunities to discover better solutions.

> For Module 14.1, I selected new input combinations informed by the earlier observations and the characteristics of the eight functions. This remains a heuristic strategy rather than a formally optimised exploration–exploitation policy. As the dataset grows, a more systematic approach could help determine when to investigate promising regions and when to explore alternatives.

**3. How would SVMs change my approach?**
> A soft-margin Support Vector Machine (SVM) could help classify observed input combinations into high- and low-performance regions. By defining a performance threshold and labelling historical observations accordingly, a classifier could identify regions associated with better outcomes and help guide subsequent queries.

> A kernel SVM could be useful if the relationship between the input variables and performance is nonlinear, as it can represent more complex decision boundaries.

> However, SVM classification predicts categories rather than exact numerical outputs. Support Vector Regression (SVR) could instead estimate continuous outputs. These approaches would need to be implemented and evaluated before determining whether they improve the current strategy. I have not yet trained an SVM or used its predictions to select the submitted queries.

**4. What limitations of my current approach become apparent as the dataset grows?**
> Although the dataset is growing, the number of observations remains small relative to the search space, particularly for Functions 7 and 8, which have six and eight dimensions respectively. The available observations may therefore provide only a partial picture of the underlying response surfaces.

> Another limitation is that heuristic selection does not systematically quantify uncertainty or model interactions between input dimensions. Although some queries establish new best results, individual improvements do not demonstrate that the global optimum has been found.

> I also cannot conclude that overfitting has occurred or that particular dimensions are irrelevant without fitting and evaluating an appropriate model. A more systematic modelling approach could help identify important relationships, assess predictive performance and guide future queries more effectively.

**5. How does this black-box exercise prepare me for real-world data science?**
> This exercise demonstrates how data scientists make decisions when the underlying system is unknown and each experiment provides only partial information.

> It reinforces the importance of analysing historical observations, developing defensible hypotheses, evaluating outcomes and adjusting strategies when results do not meet expectations. It also highlights the need to balance the investigation of promising options with exploration of alternatives.

> These principles apply to real-world problems such as pricing optimisation, hyperparameter selection, drug discovery and process improvement, where experiments may be expensive and the best solution is not known in advance. The exercise also emphasises the importance of distinguishing observed evidence from assumptions and avoiding conclusions that exceed what the available data supports.

> **Note on Online Tools:** Online tools were used to review grammatical accuracy, improve clarity and readability, and enhance the presentation of this submission. The strategic decisions and interpretation of the observed results reflect my analysis of the available data and the assignment requirements.


## Comparative performance and best-observed results

### Table A — Consolidated output history

> All values are actual outputs returned by the portal. A higher output is better because each function is a maximisation problem.

| Function | Initial Best | Week 1 — 12.1 | Week 2 — 13.1 | Week 3 — 14.1 | Best Observed So Far | Source of Best |
|---|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.831503688340229e-16` | Week 2 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.027375645` | Week 1 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-3.996827359512991` | Week 3 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `1321.761858822` | Week 1 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-0.544254458` | Week 1 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.4063113239014837` | Week 3 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.6093` | Week 1 |

### Table B — Cumulative comparison and weekly observation

> This table keeps each submission's actual output in chronological order and states whether the latest submission established a new best. The “Observation” column compares the latest output against the best result available before that submission.

| Function | Initial Best | Week 1 Submission | Week 2 Submission | Week 3 Submission | Observation after Week 3 |
|---|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | Week 2 remains the best. |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | Week 2 remains the best. |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | Week 1 remains the best. |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | Week 3 established a new best. |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | Week 1 remains the best. |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | Week 1 remains the best. |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | Week 3 established a new best. |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | Week 1 remains the best. |


### Evaluation summary after Week 3

- **New bests in Week 3:** F4 and F7.
- **Best remains from Week 2:** F1 and F2.
- **Best remains from Week 1:** F3, F5, F6 and F8.
- The weekly output history is retained even when a submission does not improve the best observed result. These observations guide the next query but do not prove that a global optimum has been found.

## Week 3 — Module 14.1 observations

> Week 3 established new best observed outputs for F4 and F7. The other six submissions did not exceed the best output already recorded for their functions. F8 improved relative to its Week 2 output, but it did not exceed the Week 1 best. A higher output than the immediately preceding submission is not necessarily a new best across the full history.

> The next query should be guided by the cumulative observations: retain or refine promising regions where outputs improve, and reconsider the search region when a submission fails to improve. This is a heuristic-based interpretation of the observed results; the records do not establish that a global optimum has been found.

## Week 3 query-selection rationale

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

## 5. Final reflection — Capstone 14.1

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

