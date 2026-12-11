### Capstone Week 8 - Module 19.1 (Foundations of Genarative AI & Large Language Models (LLM's)): Refining your strategies for the black-box optimisation challenge - Section A


1. Prompt Patterns: Simplified versus Structured Approaches
> Throughout the capstone, I used an LLM primarily as a brainstorming companion and coding assistant rather than as the actual optimisation engine. My approach was closest to structured, context-rich prompting, incorporating historical query coordinates, corresponding objective-function values and previous optimisation results. Providing this context helped generate more relevant suggestions and gave us a basis for discussing alternative strategies. I found that simply asking for new coordinates without sufficient context would be less useful.

2. Decoding Settings and Their Impact
> Temperature, top-p and top-k influence the variability of LLM responses, while max-tokens controls the response length. In the context of numerical optimisation, consistency and relevance are more important to me than generating highly varied responses. I therefore focused more on providing sufficient context and clear instructions than on systematically experimenting with decoding parameters. I did not conduct a controlled comparison of different decoding configurations during the capstone.

3. Token Boundaries and Unusual Input Strings
> One important consideration was maintaining the numerical input format required by the capstone portal. Each function has a different dimensionality, and the proposed coordinates must remain within the specified search boundaries. I used explicit formatting instructions to minimise ambiguity and checked that the suggested inputs followed the expected structure. This was particularly important when handling higher-dimensional functions.

4. Limitations with 17 Data Points
> Although the cumulative dataset provided useful historical information, 17 observations are still relatively limited when attempting to understand a complex black-box function. An LLM can identify apparent patterns in the available information, but it does not automatically understand the underlying mathematical behaviour of the objective function. This reinforced my decision to use the LLM as a supporting tool rather than rely on its suggestions as statistically validated predictions.

5. Strategies to Reduce Hallucinations
> I found that providing the complete optimisation history, clearly stating the constraints and checking suggestions against the available data helped reduce unsupported recommendations. More importantly, I did not treat an LLM-generated suggestion as an improvement simply because its reasoning sounded convincing. The actual objective-function output remained the final measure of success.

6. Scaling Prompting Strategies for Larger Datasets
> With larger datasets, I would consider summarising the optimisation history, identifying the best-performing regions and highlighting areas that have received less attention. This would provide the LLM with relevant context without unnecessarily increasing prompt length. I would also explore more systematic ways of combining LLM-assisted reasoning with statistical optimisation methods as the dimensionality and complexity of the functions increase.

7. Balancing Exploration, Risk and Computational Constraints
> The capstone demonstrated the importance of balancing exploration and exploitation. While historical observations help identify promising regions, focusing exclusively on those regions can limit the search. Our actual optimisation approach therefore used Gaussian Process regression with a Matérn kernel and acquisition functions such as Expected Improvement, Probability of Improvement and Upper Confidence Bound. The LLM supported discussions around candidate selection and alternative strategies, while the GP-based approach provided the statistical framework for optimisation.

> Overall, I see the LLM as a useful supporting component in the optimisation workflow, particularly for reasoning, coding assistance and exploring alternative approaches. However, the actual BBO process remained grounded in Gaussian Process modelling and acquisition functions, with objective-function feedback determining whether proposed inputs delivered genuine improvements.


### Week 8 - Analysis

### 1. Eight-week output history

> All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations.

| Function | Initial best | W1 — 12.1 | W2 — 13.1 | W3 — 14.1 | W4 — 15.1 | W5 — 16.1 | W6 — 17.1 | W7 — 18.1 | W8 — 19.1 | Best observed through Week 8 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `5.803315472230092e-13` | `5.803315472230092e-13` | Week 8 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6011504336952722` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.02130365500639359` | `-0.013898556666118583` | Week 7 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.3541934403247926` | `0.5015103143906221` | Week 5 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5931.056863459192` | `5931.056863459192` | Week 8 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.33452830903563097` | `-0.33452830903563097` | Week 8 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.2382263170725434` | `2.2382263170725434` | Week 8 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.924381` | `9.9271901204439` | Week 4 |

### 2. Week 8 submission and comparison

| Function | Week 8 submitted input | Strategy allocation | Week 8 output | Best before Week 8 | Week 8 result |
|---|---|---|---:|---:|---|
| F1 | `0.49750000, 0.64550000` | PI | `5.803315472230092e-13` | `4.041191330288987e-13` | New cumulative best |
| F2 | `0.69950000, 0.93050000` | EI | `0.6011504336952722` | `0.6898318809204292` | No new cumulative best |
| F3 | `0.49000000, 0.60900000, 0.37600000` | PI | `-0.02130365500639359` | `-0.013898556666118583` | No new cumulative best |
| F4 | `0.36500000, 0.40000000, 0.44000000, 0.41000000` | UCB | `0.3541934403247926` | `0.5015103143906221` | No new cumulative best |
| F5 | `0.99000000, 0.94000000, 0.98500000, 0.91500000` | EI | `5931.056863459192` | `5833.796207374595` | New cumulative best |
| F6 | `0.42500000, 0.21000000, 0.73500000, 0.66500000, 0.12500000` | UCB | `-0.33452830903563097` | `-0.40462988169177844` | New cumulative best |
| F7 | `0.09500000, 0.04200000, 0.56000000, 0.25500000, 0.35500000, 0.47000000` | EI | `2.2382263170725434` | `2.1493219927147833` | New cumulative best |
| F8 | `0.16500000, 0.14500000, 0.19000000, 0.04800000, 0.95500000, 0.44500000, 0.32000000, 0.45500000` | PI | `9.924381` | `9.9271901204439` | No new cumulative best |
## 3. Week 8 interpretation

> Week 8 established **four new cumulative best-observed outputs**:

- **F1 (PI):** improved from `4.041191330288987e-13` (Week 5) to `5.803315472230092e-13`.
- **F5 (EI):** improved from `5833.796207374595` (Week 7) to `5931.056863459192`.
- **F6 (UCB):** improved from `-0.40462988169177844` (Week 6) to `-0.33452830903563097`. For a maximisation problem, the less-negative value is better.
- **F7 (EI):** improved from `2.1493219927147833` (Week 7) to `2.2382263170725434`.

F2, F3, F4 and F8 did not exceed their previous cumulative bests. F8's Week 8 output (`9.924381`) was close to, but below, its Week 4 best (`9.9271901204439`).

### 4. Acquisition strategy record and interpretation

> The Week 8 allocation continued the use of all three acquisition functions:

- **Expected Improvement (EI):** balances improvement-seeking with uncertainty; it is not purely exploration or exploitation.
- **Probability of Improvement (PI):** exploitation-oriented because it prioritises the probability of exceeding the current best, and can underweight the magnitude of improvement.
- **Upper Confidence Bound (UCB):** exploration-oriented when its uncertainty weight is positive; the balance depends on the chosen parameter.

### Week 8 allocation (Module 19.1)

- PI: F1, F3 and F8.
- EI: F2, F5 and F7.
- UCB: F4 and F6.
- New cumulative bests: F1 under PI, F5 and F7 under EI, and F6 under UCB.
- PI did not establish new bests for F3 or F8; EI did not establish a new best for F2; UCB did not establish a new best for F4.

> EI established two new bests from three assigned functions; PI and UCB each established one. These counts are descriptive only. The functions differ, and the allocation was not a controlled comparison, so the results do not prove that one acquisition function is universally superior.

### 5. Cumulative best-observed summary after Week 8

| Function | Best observed output | Source | Week 8 established new best? |
|---|---:|---|---|
| F1 | `5.803315472230092e-13` | Week 8 | Yes |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.013898556666118583` | Week 7 | No |
| F4 | `0.5015103143906221` | Week 5 | No |
| F5 | `5931.056863459192` | Week 8 | Yes |
| F6 | `-0.33452830903563097` | Week 8 | Yes |
| F7 | `2.2382263170725434` | Week 8 | Yes |
| F8 | `9.9271901204439` | Week 4 | No |

### 6. Implications for Week 9 — Module 20.1

1. Retain the complete cumulative input–output history for all eight functions; do not rely only on the latest weekly submissions.
2. Investigate the new bests for F1, F5, F6 and F7 using the complete GP posterior and acquisition scores, rather than assuming the same strategy will always work.
3. For F5 and F7, retain the Week 8 observations as the current best-known points and assess their surrounding regions before selecting the next candidates.
4. For F1, preserve numerical precision when comparing outputs because the absolute values are very small, even though Week 8 exceeded the previous best.
5. Review F2, F3, F4 and F8 using their complete histories. One round without improvement does not establish that a strategy is unsuitable.
6. Continue recording the acquisition allocation and parameters. Comparisons between PI, EI and UCB should remain cautious because the functions differ and the allocation is not a controlled experiment.

> No Week 9 candidate inputs are proposed in this analysis. Those should be selected only after reviewing the cumulative dataset and Module 20.1 task requirements.

### 7. Data integrity and tracking rule

> The cumulative dataset retains every original observation and every weekly input/output pair. The Week 8 entries are the values supplied in the portal confirmation. Best-observed values are updated only when the new output is strictly higher. Missing historical strategy attribution is left explicitly undocumented rather than guessed.

