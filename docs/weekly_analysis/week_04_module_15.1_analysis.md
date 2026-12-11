## Capstone - week 04_module_–_15.1 (Neural Networks & Deep Learning)— Cumulative Reference and Results (Weeks 1–4)


1. Support vectors and regions of rapid change
> Across the eight black-box functions, successive evaluations around promising input combinations helped identify regions where relatively small input changes produced noticeable output differences. For example, Function 4 improved from approximately -4.03 to -4.00, while Function 7 improved from approximately 1.365 to 1.406. Although I did not explicitly train an SVM to identify support vectors, observations near promising regions illustrate why boundary points can be valuable when distinguishing better-performing areas from less promising ones.

2. Gradients and query selection
> Neural-network gradients and backpropagation can indicate how changes in individual inputs influence predictions and identify directions that may improve the objective. For this submission, I implemented a Gaussian Process (GP) surrogate with Expected Improvement (EI) to generate proposed inputs for all eight functions. This approach uses predicted performance and uncertainty to guide query selection without requiring a neural network or its gradients.

3. Classification of good and bad outputs
> The optimisation problem could be reframed as a classification task by labelling outputs as promising or less promising relative to a chosen threshold. Logistic regression provides an interpretable baseline, SVMs can model more complex decision boundaries, and neural networks can capture nonlinear relationships. However, classification loses information about the magnitude of objective values. I therefore retained the numerical outputs for optimisation and used classification as a complementary conceptual approach.

4. Appropriate model selection
> Linear regression offers interpretability but may not capture complex nonlinear behaviour. SVMs can identify separating boundaries, while neural networks offer greater flexibility at the cost of additional tuning and interpretation. For the current black-box optimisation task, GP regression with EI is appropriate because it combines predictions with uncertainty estimates, supporting systematic query selection when evaluations are limited.

5. Influential input variables
> Identifying influential variables could help prioritise dimensions for further investigation. Neural-network gradients or sensitivity analysis can quantify how predictions respond to individual inputs. I have not calculated neural-network gradients or established a definitive ranking of influential variables. This remains a potential extension to the current GP-based approach.

6. Decision boundaries and backpropagation
> A neural network could classify observations into promising and less promising regions and approximate the boundary between them. Backpropagation calculates gradients through the network, helping explain how input changes affect predictions. Since I have not trained a classification network for these functions, I cannot empirically assess its boundary accuracy or visualise its gradients. These concepts nevertheless provide useful directions for further investigation.

7. Nonlinear patterns and model complexity
> The eight functions differ in dimensionality and observed output behaviour, making a consistent input-selection strategy valuable. Neural networks can capture nonlinear relationships but require careful tuning and interpretation. GP regression offers an alternative by modelling nonlinear responses while estimating predictive uncertainty. Combining the cumulative observations with EI provides a repeatable approach to selecting candidate inputs and evaluating their actual performance.

Conclusion
> In this module, I progressed from heuristic-guided input selection to a systematic, model-driven approach using GP regression and Expected Improvement. I applied this approach to the cumulative observations from all eight black-box functions to generate the proposed Module 15.1 inputs. This provides a repeatable method for balancing predicted performance with uncertainty when selecting new queries. The actual portal outputs will determine whether these inputs improve the best observed results. Neural-network surrogates, gradients and sensitivity analysis remain potential extensions for further investigation.

### Comparative performance and best-observed results

### Table A — Consolidated output history

> All values are actual outputs returned by the portal. A higher output is better because each function is a maximisation problem.

| Function | Initial Best | Week 1 — 12.1 | Week 2 — 13.1 | Week 3 — 14.1 | Week 4 — 15.1 | Best Observed So Far | Source of Best |
|---|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `7.831503688340229e-16` | Week 2 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.027375645` | Week 1 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `-0.150823585902145` | Week 4 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `3099.573100723827` | Week 4 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-0.544254458` | Week 1 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.804958884327331` | Week 4 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.9271901204439` | Week 4 |


### Table B — Cumulative comparison and weekly observation

> This table keeps each submission's actual output in chronological order and states whether the latest submission established a new best. The “Observation” column compares the latest output against the best result available before that submission.

| Function | Initial Best | Week 1 Submission | Week 2 Submission | Week 3 Submission | Week 4 Submission | Observation after Week 4 |
|---|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | Week 2 remains the best. |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | Week 2 remains the best. |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | Week 1 remains the best. |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | Week 4 established a new best. |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | Week 4 established a new best. |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | Week 1 remains the best. |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | Week 4 established a new best. |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | Week 4 established a new best. |


### Evaluation summary after Week 4

> - **New bests in Week 4:** F4, F5, F7 and F8.
> - **Best remains from Week 2:** F1 and F2.
> - **Best remains from Week 1:** F3 and F6.
> - Week 4 established four new best observed outputs. The other four submissions did not exceed their previous bests. All weekly observations remain in the record, including results that did not establish a new best. These observations guide subsequent queries but do not prove that a global optimum has been found.

## Week 4 — Module 15.1 observations

> Week 4 established new best observed outputs for F4, F5, F7 and F8. F4 improved from the previous best of approximately -3.996827 to -0.150824; because the objective is maximisation, this is a substantial improvement despite the output remaining negative. F5 increased from 1321.761859 to 3099.573101. F7 improved from 1.406311 to 1.804959, and F8 improved from 9.609300 to 9.927190.

> F1, F2, F3 and F6 did not exceed their previous best observed outputs. In particular, F1 and F2 returned lower values than their Week 2 bests; F3 remained below its Week 1 best; and F6 returned a lower value than its Week 1 best. The next query-selection decisions should use the full cumulative input-output history and the Gaussian Process and acquisition-function approach applied in the preceding round. The records identify best observed values only; they do not establish that any global optimum has been found.

## 4. Week 1 query-selection rationale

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

### 5. Final reflection — Capstone 15.1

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

