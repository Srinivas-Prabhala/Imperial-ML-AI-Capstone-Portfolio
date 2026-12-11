## Capstone week 06 - Module 17.1 - (Neural Networks & Deep Learning - Part 3) : Refining your strategies for the black-box optimisation challenge - Section A - Task Submission 


> The relationship between Convolutional Neural Networks (CNNs) and Bayesian Black-Box Optimisation (BBO) provides an interesting perspective on how complex systems progressively improve through accumulated information and refinement.

**1. Progressive feature extraction and refinement of BBO strategy**

> CNNs progressively extract features, starting with simple patterns such as edges and textures before identifying more complex structures. This influenced how I approached BBO. Rather than treating every new query as an independent experiment, I used cumulative input-output observations to identify promising regions and refine subsequent queries. Gaussian Processes (GPs) provide a surrogate representation of the unknown objective functions, allowing optimisation decisions to become increasingly informed by previous evaluations.

**2. Parallels between CNN breakthroughs and incremental BBO improvements**

> Architectures such as LeNet demonstrated how improvements in network architecture could advance computer vision. Similarly, the BBO capstone involves incremental improvements through repeated experimentation. Each submission adds another observation to the cumulative dataset. Some queries establish new best results, while others do not. Both outcomes provide useful information for subsequent decisions. The important consideration is continuous refinement rather than expecting every iteration to produce an improvement.

**3. Balancing exploration, computational cost and overfitting**

> CNN training involves trade-offs between model complexity, computational requirements and generalisation. I encountered a comparable decision-making challenge in BBO when selecting query points. Excessive exploration can consume the limited evaluation budget, whereas excessive exploitation can restrict the search to regions that have already demonstrated promising results.

> I therefore experimented with different acquisition functions. Expected Improvement (EI) was retained as the primary strategy for several functions, while Probability of Improvement (PI) and Upper Confidence Bound (UCB) were introduced for selected functions. This allowed different exploration-exploitation preferences to be tested rather than applying one acquisition strategy indiscriminately.

**4. Convolutions, pooling, activations and loss functions**

> Convolutional layers extract patterns, pooling reduces dimensionality, activation functions introduce non-linearity, and loss functions provide feedback on prediction errors. These concepts helped me think more carefully about how models use information and improve through feedback.

> Although a Gaussian Process does not operate like a CNN, there is a useful conceptual parallel: both approaches use available information to guide subsequent decisions. In BBO, every new input-output observation updates the surrogate model, influencing its predictions and uncertainty estimates. The acquisition function then uses this information to recommend another query.

**5. Real-world deployment challenges and benchmarking**

> The discussion of deploying CNNs in edge AI systems highlights that predictive performance alone is insufficient. Computational cost, inference speed, memory requirements and practical constraints also determine whether a model is suitable for deployment.

> Similarly, success in BBO should not be measured only by an individual high output. I would consider the best observed objective value, improvement across iterations, evaluation budget, convergence behaviour and computational efficiency. This provides a more meaningful assessment of optimisation performance.

**Conclusion**

> The CNN concepts reinforced the importance of progressive refinement, efficient use of information and balancing performance against practical constraints. These principles are equally relevant to my BBO capstone, where cumulative observations, Gaussian Process modelling and acquisition-function selection guide the search for improved solutions.


### Week 6 — Module 17.1 update

> Week 6 actual portal inputs and outputs have been appended as the next observation for each function. The updated record contains all original observations and six weekly submissions per function. The updated observation totals are: F1 16, F2 16, F3 21, F4 36, F5 26, F6 26, F7 36 and F8 46.

> All eight functions are maximisation problems. The Week 6 cumulative bests are F5, F6 and F7; the other five functions retain their previous best observations. These are best observed values, not verified global optima.


##  Capstone 12.1–17.1 — Cumulative Analysis and Results (Weeks 1–6)



## 1. Six-week output history

> All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations in the supplied cumulative dataset.

| Function | Initial best | Week 1 — 12.1 | Week 2 — 13.1 | Week 3 — 14.1 | Week 4 — 15.1 | Week 5 — 16.1 | Week 6 — 17.1 | Best observed through Week 6 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `4.041191330288987e-13` | Week 5 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.027375645` | Week 1 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `0.5015103143906221` | Week 5 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `3943.6050439300657` | Week 6 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.40462988169177844` | Week 6 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `1.9019469938623517` | Week 6 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9271901204439` | Week 4 |

## 2. Week 6 submission and comparison

| Function | Week 6 submitted input | Week 6 output | Best before Week 6 | Week 6 result |
|---|---|---:|---:|---|
| F1 | `0.491353, 0.626864` | `1.1626016641555951e-13` | `4.041191330288987e-13` | No new cumulative best |
| F2 | `0.697765, 0.929273` | `0.5816397734360063` | `0.6898318809204292` | No new cumulative best |
| F3 | `0.483452, 0.607498, 0.332266` | `-0.05039186626748979` | `-0.027375645` | No new cumulative best |
| F4 | `0.384264, 0.377735, 0.362757, 0.470347` | `-1.0703836216030136` | `0.5015103143906221` | No new cumulative best |
| F5 | `0.647949, 0.913194, 0.996098, 0.996893` | `3943.6050439300657` | `3099.5731007238273` | New cumulative best |
| F6 | `0.408727, 0.196621, 0.752463, 0.682048, 0.110376` | `-0.40462988169177844` | `-0.544254458` | New cumulative best |
| F7 | `0.065565, 0.076061, 0.071662, 0.235993, 0.359335, 0.799568` | `1.9019469938623517` | `1.8049588843273305` | New cumulative best |
| F8 | `0.009967, 0.046289, 0.053668, 0.087761, 0.967349, 0.864627, 0.048038, 0.585605` | `9.758517416988` | `9.9271901204439` | No new cumulative best |

## 3. Week 6 interpretation

> Week 6 established **three new cumulative best observed outputs**:

- **F5:** improved from `3099.5731007238273` (Week 4) to `3943.6050439300657` (Week 6).
- **F6:** improved from `-0.544254458` (Week 1) to `-0.40462988169177844` (Week 6). Because this is maximisation, the less-negative value is better.
- **F7:** improved from `1.8049588843273305` (Week 4) to `1.9019469938623517` (Week 6).

> F1, F2, F3, F4 and F8 did not exceed their previous cumulative bests. F3 did improve relative to its immediately preceding Week 5 output (from `-0.39820064255788024` to `-0.05039186626748979`), but it remained below its Week 1 best of `-0.027375645`. F1, F2, F4 and F8 all returned lower outputs than in Week 5.

## 4. Acquisition strategy record and interpretation

> The strategy labels below reflect the available capstone records and the strategy allocation already documented for Weeks 5 and 6. Weeks 2 and 3 used heuristic input selection; no formal EI, PI or UCB acquisition function was used. Those cells are deliberately marked “Not documented” rather than inferred. Week 1 is described using the initial query-selection rationale, not retrospectively relabelled as EI, PI or UCB. Week 4 is recorded as the GP + EI baseline used in the Week 4 approach.

- **Expected Improvement (EI):** balances improvement-seeking with uncertainty; its behaviour depends on the improvement parameter and model scale. It is therefore labelled **Balanced**, not purely exploration or exploitation.
- **Probability of Improvement (PI):** exploitation-oriented because it prioritises the probability of exceeding the current best, and can underweight the magnitude of improvement.
- **Upper Confidence Bound (UCB):** exploration-oriented when its uncertainty weight is positive; the exploration–exploitation balance depends on the chosen parameter.
- **Initial/manual heuristic:** classifications follow the Week 1 query-selection rationale in the supplied analysis.

> The six-week function-by-function strategy/output matrix is supplied separately in `Capstone_17.1_Week_1_to_Week_6_Strategy_Snapshot.md` for use in the Module 18.1 theoretical discussion.

### Week 5 allocation (Module 16.1)

- PI: F1 and F2.
- UCB: F3 and F6.
- EI: F4, F5, F7 and F8.
- New cumulative bests: F1 (PI) and F4 (EI). PI improved F2 relative to Week 4 but did not exceed its Week 2 best. UCB did not establish a new best for F3 or F6. EI established a new best for F4; it did not establish new bests for F5, F7 or F8.

### Week 6 allocation (Module 17.1)

- EI: F1, F3, F4, F5 and F7.
- PI: F2.
- UCB: F6 and F8.
- New cumulative bests: F5 and F7 under EI, and F6 under UCB. PI did not establish a new best for F2. EI did not establish new bests for F1, F3 or F4; UCB did not establish a new best for F8.

> These observations are useful for deciding what to test next, but the number of trials is small and the functions differ in dimensionality and response behaviour. The counts of new bests are descriptive, not a controlled comparison proving that one acquisition function is universally superior.

## 5. Cumulative best-observed summary after Week 6

| Function | Best observed output | Source | Week 6 established new best? |
|---|---:|---|---|
| F1 | `4.041191330288987e-13` | Week 5 | No |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.027375645` | Week 1 | No |
| F4 | `0.5015103143906221` | Week 5 | No |
| F5 | `3943.6050439300657` | Week 6 | Yes |
| F6 | `-0.40462988169177844` | Week 6 | Yes |
| F7 | `1.9019469938623517` | Week 6 | Yes |
| F8 | `9.9271901204439` | Week 4 | No |

## 6. Implications for Week 7 — Module 18.1

1. Retain the full cumulative input–output history; do not train the GP on only the latest weekly submissions.
2. Treat the Week 6 improvements on F5, F6 and F7 as evidence worth investigating, not proof that the corresponding acquisition function is always best.
3. Review F1, F2, F3, F4 and F8 using their complete observed data, posterior mean and uncertainty, and acquisition scores before selecting a new query.
4. Avoid assigning a strategy solely from whether the last output improved. A single observation can be affected by the location queried, model fit, kernel, hyperparameters and acquisition settings.
5. Where practical, compare candidate strategies on a consistent basis and record both the acquisition function and its parameters.

> No Week 7 candidate inputs are proposed in this analysis. Those should be generated only after reviewing the cumulative dataset and the Module 18.1 task requirements.

## 7. Data integrity and tracking rule

> The cumulative dataset retains every original observation and every weekly input/output pair. The Week 6 entries are the values supplied in the portal confirmation. Best-observed values are updated only when the new output is strictly higher. Missing historical strategy attribution is left explicitly undocumented rather than guessed.


