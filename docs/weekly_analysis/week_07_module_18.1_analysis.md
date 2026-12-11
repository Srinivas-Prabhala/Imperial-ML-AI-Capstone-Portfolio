## **Capstone - Week 07 - Module 18.1 (Hyperparameters & Hyperparameter Tuning) — Week 7 Cumulative Dataset (including original observations and Weeks 1–7)**

> Over the seven rounds of the black-box optimisation challenge, I have gradually changed the way I approach the problem. What started as manual adjustments and educated guesses has developed into a more structured approach using Gaussian Processes and Bayesian optimisation. One of the most important things I have realised is that different optimisation problems do not necessarily respond well to the same strategy.

**1. Which hyperparameters did I choose to tune, and why did I prioritise them?**

> I focused on all the available input variables across the eight functions, rather than limiting the search to particular variables. The functions range from two to eight dimensions, and each presents a different optimisation challenge. My priority was to make the best possible use of the available input-output observations and identify areas of the search space that offered better opportunities for improvement.

**2. How has my query strategy changed compared with earlier rounds?**

> During the first three rounds, I relied mainly on manual adjustments and heuristic decisions. From Week 4 onwards, I moved towards GP-based Bayesian optimisation, initially using Expected Improvement (EI) as a common strategy across all eight functions.

> As the results accumulated, I started experimenting with Probability of Improvement (PI) and Upper Confidence Bound (UCB). Rather than applying one acquisition function everywhere, I began selecting strategies according to the behaviour of individual functions.

> For the seventh round, I selected PI for F1 and F3, UCB for F2 and F6, and EI for F4, F5, F7 and F8. This was a deliberate attempt to make the optimisation process more adaptive.

**3. Which tuning methods did I apply, and what trade-offs did I notice?**

> My main approaches were manual adjustment and Bayesian optimisation. I did not conduct separate grid search or random search experiments, or use Hyperband. Random candidate generation was, however, incorporated into the Bayesian optimisation process.

> One of the biggest considerations has been balancing exploration and exploitation. PI focuses on the probability of improving the current best result, UCB gives greater consideration to uncertainty, while EI attempts to balance the two by considering both the likelihood and potential magnitude of improvement.

> The results so far have reinforced my view that there is no single acquisition function that works equally well for every objective. The strategy needs to be selected with the characteristics of each function in mind.

**4. What limitations might become clearer as the dataset grows?**

> Although additional observations can improve the GP model's understanding of the search space, they do not automatically guarantee better predictions. Higher-dimensional functions, particularly F7 and F8, present additional challenges. Noise, multiple local optima and the choice of GP hyperparameters can also influence the results.

> Another concern is spending too many queries around an apparently promising region while overlooking other possibilities. This makes it important to retain the complete historical dataset and consider both predicted performance and uncertainty when selecting new queries.

**5. How might I apply these techniques to larger datasets and more complex ML/AI projects?**

> I see considerable potential for Bayesian optimisation in practical ML projects, particularly when model training is computationally expensive. It could be applied to tuning neural networks and other complex models where repeated experiments consume significant time and resources.

> The JetBrains research paper we discussed also introduced an interesting direction: combining search-space partitioning with local Bayesian optimisation. I would consider exploring similar hybrid approaches, alongside parallel evaluations and systematic experiment tracking, when working with larger optimisation problems.

**6. How does this challenge prepare me for professional ML/AI practice?**

> For me, one of the most valuable aspects of this challenge has been working with incomplete information. In professional environments, particularly across telecom, financial services, insurance and healthcare, we rarely have complete visibility into how a system behaves. Evaluations can be expensive, observations can be noisy, and decisions often need to be made with limited evidence.

> This experience has reinforced the importance of questioning model predictions, understanding uncertainty and being prepared to change direction when the results do not support the original approach. I now see optimisation less as a one-time exercise and more as a continuous process of experimentation, evaluation and refinement.

### **Week 07 - Submission Analysis**

## 1. Seven-week output history

> All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations in the supplied cumulative dataset.

| Function | Initial best | Week 1 — 12.1 | Week 2 — 13.1 | Week 3 — 14.1 | Week 4 — 15.1 | Week 5 — 16.1 | Week 6 — 17.1 | Week 7 — 18.1 | Best observed through Week 7 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `4.041191330288987e-13` | Week 5 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.013898556666118583` | Week 7 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.5015103143906221` | Week 5 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5833.796207374595` | Week 7 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.40462988169177844` | Week 6 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.1493219927147833` | Week 7 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.9271901204439` | Week 4 |

## 2. Week 7 submission and comparison

| Function | Week 7 submitted input | Strategy | Week 7 output | Best before Week 7 | Week 7 result |
|---|---|---|---:|---:|---|
| F1 | `0.486122, 0.644885` | PI | `6.9457066084231195e-15` | `4.041191330288987e-13` | No new cumulative best |
| F2 | `0.704741, 0.938786` | UCB | `0.5464105429090778` | `0.6898318809204292` | No new cumulative best |
| F3 | `0.488817, 0.607819, 0.378683` | PI | `-0.013898556666118583` | `-0.027375645` | New cumulative best |
| F4 | `0.319840, 0.392292, 0.503450, 0.448496` | EI | `-1.9074904006450626` | `0.5015103143906221` | No new cumulative best |
| F5 | `0.995097, 0.928890, 0.990615, 0.905230` | EI | `5833.796207374595` | `3943.6050439300657` | New cumulative best |
| F6 | `0.239969, 0.164326, 0.749968, 0.240190, 0.046563` | UCB | `-0.9835920364008406` | `-0.40462988169177844` | No new cumulative best |
| F7 | `0.090009, 0.035785, 0.569421, 0.248090, 0.348079, 0.459641` | EI | `2.1493219927147833` | `1.9019469938623517` | New cumulative best |
| F8 | `0.202754, 0.075985, 0.232927, 0.056100, 0.902984, 0.500055, 0.232239, 0.840361` | EI | `9.9196469963289` | `9.9271901204439` | No new cumulative best |

## 3. Week 7 interpretation

> Week 7 established **three new cumulative best observed outputs**:

- **F3:** improved from `-0.027375645` (Week 1) to `-0.013898556666118583` (Week 7). Because this is maximisation, the less-negative value is better.
- **F5:** improved from `3943.6050439300657` (Week 6) to `5833.796207374595` (Week 7).
- **F7:** improved from `1.9019469938623517` (Week 6) to `2.1493219927147833` (Week 7).

> F1, F2, F4, F6 and F8 did not exceed their previous cumulative bests. F8's Week 7 output (`9.9196469963289`) was close to, but lower than, its Week 4 best (`9.9271901204439`).

### F5 observation for follow-up

> F5 produced a substantial increase from Week 6 to Week 7. Comparing the two submitted points, X1 increased from `0.647949` to `0.995097`, X2 increased from `0.913194` to `0.928890`, X3 remained near `0.99` (`0.996098` to `0.990615`), and X4 decreased from `0.996893` to `0.905230`. This is a useful observed association to investigate: the new high output occurred at a point with a higher X1 and X2 and a lower X4, while X3 stayed in a similar high range.

> However, all four coordinates changed between the two observations. The output difference therefore cannot isolate the effect of any single input dimension, establish causality, or confirm that X3 is less influential. These are hypotheses about the sampled region, not verified sensitivity conclusions. Retain the full F5 history and use the GP posterior and acquisition scores to guide the next candidate rather than treating one coordinate-wise comparison as proof.

### 4. Acquisition strategy record and interpretation

> The strategy labels below reflect the available capstone records and the documented strategy allocation for Weeks 5–7. Weeks 1–3 used heuristic input selection. From Week 4 onward, acquisition-function methods were introduced, with the function-specific strategy and results documented for each subsequent week.. Week 1 is described using the initial query-selection rationale, not retrospectively relabelled as EI, PI or UCB. Week 4 is recorded as the GP + EI baseline used in the Week 4 approach.

- **Expected Improvement (EI):** balances improvement-seeking with uncertainty; its behaviour depends on the improvement parameter and model scale. It is therefore labelled **Balanced**, not purely exploration or exploitation.
- **Probability of Improvement (PI):** exploitation-oriented because it prioritises the probability of exceeding the current best, and can underweight the magnitude of improvement.
- **Upper Confidence Bound (UCB):** exploration-oriented when its uncertainty weight is positive; the exploration–exploitation balance depends on the chosen parameter.
- **Initial/manual heuristic:** classifications follow the Week 1 query-selection rationale in the supplied analysis.

> The seven-week function-by-function strategy/output record is summarised below.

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

### Week 7 allocation (Module 18.1)

- PI: F1 and F3.
- UCB: F2 and F6.
- EI: F4, F5, F7 and F8.
- New cumulative bests: F3 under PI, and F5 and F7 under EI. UCB did not establish a new best for F2 or F6. PI did not establish a new best for F1. EI did not establish new bests for F4 or F8.

> In Week 7, EI established two new bests from four assigned functions (F5 and F7), PI established one from two (F3), and UCB established none from two. These counts are descriptive only. The functions differ, the number of trials is small, and the allocation was not a controlled comparison; they do not prove that one acquisition function is universally superior.

### 5. Cumulative best-observed summary after Week 7

| Function | Best observed output | Source | Week 7 established new best? |
|---|---:|---|---|
| F1 | `4.041191330288987e-13` | Week 5 | No |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.013898556666118583` | Week 7 | Yes |
| F4 | `0.5015103143906221` | Week 5 | No |
| F5 | `5833.796207374595` | Week 7 | Yes |
| F6 | `-0.40462988169177844` | Week 6 | No |
| F7 | `2.1493219927147833` | Week 7 | Yes |
| F8 | `9.9271901204439` | Week 4 | No |

### 6. Implications for Week 8 — Module 19.1

1. Retain the full cumulative input–output history; do not train the GP on only the latest weekly submissions.
2. Treat the Week 7 improvements on F3, F5 and F7 as evidence worth investigating, not proof that the corresponding acquisition function is always best.
3. For F5, investigate the high-output region represented by the Week 6 and Week 7 points, while using the complete dataset, posterior mean, uncertainty and acquisition scores to select the next query.
4. Review F1, F2, F4, F6 and F8 using their complete observed data before selecting a new query. A failure to set a new best in one round does not by itself establish that a strategy is unsuitable.
5. Avoid assigning a strategy solely from whether the last output improved. A single observation can be affected by the location queried, model fit, kernel, hyperparameters and acquisition settings.
6. Where practical, compare candidate strategies on a consistent basis and record both the acquisition function and its parameters.

> No Week 8 candidate inputs are proposed in this analysis. Those should be generated only after reviewing the cumulative dataset and the Module 19.1 task requirements.

### 7. Data integrity and tracking rule

> The cumulative dataset retains every original observation and every weekly input/output pair. The Week 7 entries are the values supplied in the portal confirmation. Best-observed values are updated only when the new output is strictly higher. Missing historical strategy attribution is left explicitly undocumented rather than guessed.

