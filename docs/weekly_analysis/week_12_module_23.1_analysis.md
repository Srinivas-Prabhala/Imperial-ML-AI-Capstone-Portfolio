## **Capstone - Week 12 - Module 23.1(Unsupervised Learning - Part 2 - Principle Component Analysis)**

1. How has the optimisation strategy evolved since the first few rounds? Which elements are now more structured or systematic?
> From the initial submissions, the approach progressively developed into a structured, model-based optimisation process. The early exploration provided an initial understanding of how the individual functions responded to different input combinations. We then introduced Gaussian Process (GP) modelling, using acquisition functions such as Expected Improvement (EI), Probability of Improvement (PI) and Upper Confidence Bound (UCB) to guide candidate selection.

> As the number of observations increased, the strategy became more evidence-driven. The cumulative dataset was retained and used to refit the GP models for subsequent rounds. I also began treating each of the eight functions independently, selecting acquisition strategies based on their individual performance histories rather than applying the same method across all functions.

> In Week 12, I extended this GP-based approach by experimenting with Thompson Sampling and LogEI. This allowed me to investigate alternative ways of balancing exploration and exploitation while retaining the established modelling framework.

2. Which variables or behaviours appear to drive the largest variation in results, similar to principal components in PCA?
> The historical results suggest that different functions exhibit different response patterns. F7 and F8 have shown encouraging improvements in recent rounds, whereas F2, F3 and F6 have struggled to exceed their earlier best-observed results. F5 demonstrated six consecutive weekly improvements between Weeks 6 and 11, followed by a substantial decline in Week 12.

> These patterns suggest that the influence of input combinations is not uniform across the functions. However, since the underlying objective functions are unknown, I cannot confidently identify individual input variables as the main drivers of variation from the observed outputs alone. A PCA-based examination of the input data could help identify correlated dimensions and combinations that account for a substantial proportion of the variation.

3. How do you decide which aspects of the strategy to keep exploring and which to refine or simplify?
> My decisions are based on the cumulative results, historical best-observed values and the performance of different acquisition strategies for each function.

> For Week 12, Thompson Sampling was selected for F1, F3 and F6, LogEI for F2, F4, F5 and F7, while UCB was retained for F8. The results were mixed: F7 and F8 established new best-observed results, while the other six functions did not.

> For the next round, I would retain approaches that have demonstrated encouraging performance, reconsider strategies where results have been inconsistent and avoid introducing additional complexity without a clear justification. This is similar to the principle behind PCA: reducing unnecessary complexity while retaining the information that contributes most to explaining variation. In optimisation, this could mean concentrating on the most informative input combinations rather than repeatedly exploring similar regions.

4. How might this round influence the next and final round of query submissions in Module 24?
> The 12th round provides useful evidence for planning the final submission. F7's continued improvement supports retaining an improvement-oriented approach, while F8's new best-observed results in both Weeks 11 and 12 provide a reason to continue with UCB provisionally.

> For F5, I would give greater consideration to returning to EI. EI accompanied new bests in Weeks 6–9 and Week 11; Week 10 also established a new best, but its acquisition allocation is unverified. These results support EI as a useful option for F5 without attributing the full Week 6–11 sequence to it. The Week 12 decline under LogEI does not by itself establish that LogEI is ineffective.

> The priority for Module 24 is to make informed, function-specific decisions while maintaining a reasonable balance between exploration and exploitation.

5. How might insights from PCA, particularly variance and removing redundancy, help interpret the Bayesian Optimisation results?
> PCA offers a useful perspective for interpreting a high-dimensional optimisation problem. Its central idea is to identify the directions that explain the greatest variation in the data while reducing the influence of redundant or highly correlated information.

> Applied to this exercise, this perspective could help identify whether certain input dimensions or combinations of dimensions provide more useful information about the observed objective values. It could also highlight areas where multiple inputs appear to behave similarly, potentially allowing the search to focus on more informative combinations.

> Although I have not performed a formal PCA analysis on the cumulative dataset, the principle is relevant to how I interpret the results. Rather than assuming that every dimension contributes equally, I would look for patterns in the historical observations and use them to guide subsequent candidate selection. This could make the optimisation process more focused and help avoid unnecessary exploration of similar regions.

### Overall reflection
> The exercise has reinforced that black-box optimisation requires an iterative and evidence-driven approach. No single acquisition function has consistently outperformed the others across all eight functions. Maintaining the cumulative dataset, evaluating different strategies and understanding the limitations of the observed results have been essential to improving the process. The final round provides an opportunity to consolidate these findings and apply the most defensible strategies.

## Capstone 12.1–23.1 — Cumulative Analysis and Results (Weeks 1–12)

### 1. Twelve-week output history

All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations.

| Function | Initial best | W1 — 12.1 | W2 — 13.1 | W3 — 14.1 | W4 — 15.1 | W5 — 16.1 | W6 — 17.1 | W7 — 18.1 | W8 — 19.1 | W9 — 20.1 | W10 — 21.1 | W11 — 22.1 | W12 — 23.1 | Best observed through Week 12 | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `5.803315472230092e-13` | `6.956728776334654e-13` | `7.6889291971285e-13` | `-3.8099768844226043e-41` | `-3.501502e-30` | `7.6889291971285e-13` | Week 10 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6011504336952722` | `0.6115327417692014` | `0.5972726399569299` | `0.6193588596082606` | `0.526653302` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.02130365500639359` | `-0.022008779393223096` | `-0.03071458290599969` | `-0.029667181637644265` | `-0.075413455` | `-0.013898556666118583` | Week 7 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.3541934403247926` | `0.4918725441689067` | `0.49468938206876745` | `0.6017912810818484` | `0.460261803` | `0.6017912810818484` | Week 11 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5931.056863459192` | `6045.060192983037` | `6102.735570024084` | `6917.275350873758` | `1157.760224` | `6917.275350873758` | Week 11 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.33452830903563097` | `-0.4855003884904683` | `-0.41415025220881585` | `-1.019454583870667` | `-1.208383717` | `-0.33452830903563097` | Week 8 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.2382263170725434` | `2.2448460219898605` | `2.2512914404139366` | `2.444720341293392` | `2.788734991` | `2.788734991` | Week 12 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.924381` | `9.929735` | `9.9297404` | `9.9499807908769` | `9.961928287` | `9.961928287` | Week 12 |

### 2. Week 12 submission and comparison

| Function | Dimensions | Week 12 submitted input | Acquisition method | Week 12 output | Best before Week 12 | Week 12 result |
|---|---:|---|---|---:|---:|---|
| F1 | 2 | `0.438868-0.218854` | Thompson Sampling | `-3.501502e-30` | `7.6889291971285e-13` | No new cumulative best |
| F2 | 2 | `0.700196-0.950840` | LogEI | `0.526653302` | `0.6898318809204292` | No new cumulative best |
| F3 | 3 | `0.968228-0.315841-0.306593` | Thompson Sampling | `-0.075413455` | `-0.013898556666118583` | No new cumulative best |
| F4 | 4 | `0.351294-0.385732-0.405655-0.371842` | LogEI | `0.460261803` | `0.6017912810818484` | No new cumulative best |
| F5 | 4 | `0.003407-0.569104-0.998849-0.900036` | LogEI | `1157.760224` | `6917.275350873758` | No new cumulative best |
| F6 | 5 | `0.862976-0.369039-0.664072-0.036960-0.172635` | Thompson Sampling | `-1.208383717` | `-0.33452830903563097` | No new cumulative best |
| F7 | 6 | `0.115165-0.144665-0.342473-0.333843-0.366557-0.607234` | LogEI | `2.788734991` | `2.444720341293392` | New cumulative best |
| F8 | 8 | `0.157733-0.206295-0.151462-0.184772-0.773321-0.613979-0.222459-0.935999` | UCB | `9.961928287` | `9.9499807908769` | New cumulative best |

### 3. Week 12 interpretation

Week 12 established **two new cumulative best-observed outputs**:

- **F7:** improved from `2.444720341293392` (Week 11) to `2.788734991` (Week 12), extending the sequence of new bests recorded each week from Week 6 through Week 12.
- **F8:** improved from `9.9499807908769` (Week 11) to `9.961928287` (Week 12), extending the recent sequence of new bests in Weeks 9–12.

The remaining six functions did not exceed their previous cumulative incumbents:

- **F1:** Week 10 remains best; Week 12 remained far below the incumbent.
- **F2:** Week 2 remains best; Week 12 was below both the Week 11 result and the Week 2 incumbent.
- **F3:** Week 7 remains best; Week 12 was lower than the incumbent and the Week 11 result.
- **F4:** Week 11 remains best; Week 12 declined relative to the incumbent.
- **F5:** Week 11 remains best; Week 12 was a substantial decline after six consecutive weekly improvements from Weeks 6–11.
- **F6:** Week 8 remains best; Week 12 declined relative to Week 11 and the incumbent.

### 4. Acquisition strategy record and interpretation

### Week 12 allocation (Module 23.1)

- **Thompson Sampling:** F1, F3 and F6.
- **LogEI:** F2, F4, F5 and F7.
- **UCB:** F8.

### Observed outcomes

- **Thompson Sampling:** none of F1, F3 or F6 established a new cumulative best in this round.
- **LogEI:** F7 established a new cumulative best; F2, F4 and F5 did not.
- **UCB:** F8 established a new cumulative best.

> These are descriptive outcomes from one weekly evaluation per function, not controlled head-to-head comparisons. They do not establish that a method caused the result or is generally superior. LogEI retains the improvement-seeking logic of EI while evaluating it in the log domain for numerical stability; it is not a fundamentally different exploration policy in exact arithmetic. Thompson Sampling explores by drawing a plausible function from the GP posterior and selecting a high point under that draw. UCB balances posterior mean and uncertainty.

### 5. Cumulative best-observed summary after Week 12

| Function | Best observed output | Source | Week 12 established new best? |
|---|---:|---|---|
| F1 | `7.6889291971285e-13` | Week 10 | No |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.013898556666118583` | Week 7 | No |
| F4 | `0.6017912810818484` | Week 11 | No |
| F5 | `6917.275350873758` | Week 11 | No |
| F6 | `-0.33452830903563097` | Week 8 | No |
| F7 | `2.788734991` | Week 12 | Yes |
| F8 | `9.961928287` | Week 12 | Yes |

### 6. Function-level observations entering the final round

| Function | Evidence through Week 12 | Week 12 method | Considerations for Week 13 |
|---|---|---|---|
| F1 | Week 10 incumbent remains best; Week 11 and Week 12 were far below it | Thompson Sampling | Review the incumbent neighbourhood and GP fit before selecting a final candidate. The Week 12 result alone does not establish that Thompson Sampling is unsuitable. |
| F2 | Week 2 incumbent remains best; repeated later evaluations have not surpassed it | LogEI | Reassess the incumbent region, surrogate fit and objective clues. The illustrative description is a noisy log-likelihood objective, potentially multimodal; the hidden function itself is not known. |
| F3 | Week 7 incumbent remains best; Week 12 declined further | Thompson Sampling | Inspect the Week 7 incumbent neighbourhood and model diagnostics; avoid assuming the posterior model is reliable where kernel parameters are at bounds. |
| F4 | Week 11 incumbent remains best; Week 12 declined | LogEI | Preserve the Week 11 incumbent and compare local refinement with uncertainty-driven alternatives. |
| F5 | Week 11 incumbent remains best after six successive new bests in Weeks 6–11; Week 12 declined sharply | LogEI | Retain the Week 11 incumbent. EI-style refinement is a reasonable candidate for the final round, but the Week 12 observation does not prove LogEI is invalid. |
| F6 | Week 8 incumbent remains best; Week 12 declined | Thompson Sampling | Revisit the Week 8 UCB-associated region and the historical Week 8 input. Note that the Week 8 point was manually selected before the scripts were prepared; its UCB label records the strategy allocation, not script-generated provenance. |
| F7 | New best in every week from Week 6 through Week 12 | LogEI | Preserve the Week 12 incumbent. Review the posterior and recent improvement pattern for possible diminishing returns; do not attribute the improvement to LogEI alone. |
| F8 | New best in Weeks 9–12; Week 11 and Week 12 used UCB | UCB | Retain UCB provisionally and inspect whether the incumbent region is approaching a plateau. |

### 7. GP diagnostics and reproducibility

> The advanced Module 23.1 candidate record used a Matérn 5/2 Gaussian Process, `alpha=1e-8`, `normalize_y=True`, two optimiser restarts, a 120,000-point candidate pool, minimum candidate distance 0.003, and function-specific seeds based on `2001 + function_id`. EI/PI used `xi=0.01`; UCB used `kappa=2.0`. Thompson Sampling drew a posterior function realisation over a reproducible subset of up to 700 feasible candidates.

> The candidate-generation diagnostics reported convergence warnings for several fits, with some fitted length scales at or near configured bounds. In particular, the recorded Week 12 advanced candidate table reported warnings for F1, F2, F3, F5, F6 and F8; F4 and F7 had none. These diagnostics matter when interpreting posterior means, uncertainty and acquisition rankings. Candidate recommendations are model-guided proposals, not guarantees.

### 8. Data integrity and tracking rules

- Every original observation and every weekly input/output pair is retained in chronological order.
- Week 12 inputs and outputs are appended as the Module 23.1 submissions.
- All eight functions are maximisation problems; for negative outputs, the less-negative value is better.
- Best-observed values are updated only when a new output is strictly higher.
- Best observed does not mean global optimum.
- Acquisition labels describe the method allocated to the submitted query; they do not establish causal superiority.
- Missing historical acquisition labels are not inferred retrospectively.
- Keep all valid portal evaluations in the cumulative dataset, including non-improving results.

### 9. Implications and plan for Week 13 — Module 24.1

1. Use the complete Week 12 cumulative dataset for every GP fit; do not train only on recent submissions.
2. Preserve all eight cumulative incumbents, particularly the new Week 12 bests for F7 and F8.
3. Review F2, F3, F4, F5 and F6 using their incumbent neighbourhoods, posterior uncertainty and fitted-kernel diagnostics before selecting the final query.
4. For F5, use the Week 6–11 EI progression as evidence supporting a return to EI-style refinement, while treating the Week 12 decline as one observation rather than proof of method failure.
5. For F6, explicitly inspect the Week 8 UCB-associated point and its local region, while preserving the provenance caveat.
6. Record the final acquisition method, parameters, GP diagnostics, candidate constraints, selected coordinates and actual portal output for every function.

> The final round should prioritise defensible, function-specific decisions rather than introducing methods merely for variety.


