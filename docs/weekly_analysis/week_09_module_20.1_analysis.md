## **Capstone Week 09 - Module 20.1 (Advanced Gen AI & LLM's) — Week 9 Cumulative Dataset (including original observations and Weeks 1–9)**

### Capstone Component 20.1: Refining your strategies for the black-box optimisation challenge - Section A - Submission


1. How do scaling laws influence your current query choices? Do you see diminishing returns or steady improvements?
> As the capstone has progressed, I have realised that having more data does not automatically guarantee better optimisation results. Each additional round gives us more information about the objective functions, but the value of that information depends on how effectively we use it.

> Across the eight functions, we have seen both steady improvements and diminishing returns. Functions such as F5 and F7 have shown encouraging progress in recent rounds, whereas F2 and F8 have remained challenging despite several attempts. This suggests that simply increasing the number of queries is not always sufficient.

> My approach has therefore shifted towards using the complete historical dataset to identify promising regions, understand previous outcomes and make more informed decisions about the next query. I also recognise that scaling the language model or increasing the amount of prompt context does not necessarily translate into better numerical predictions.

2. Where might emergent behaviours alter your expectations, and how are you preparing for them?
> One thing I have noticed throughout this exercise is that LLM-generated suggestions can sometimes appear convincing without necessarily producing better optimisation results.

> As the volume and complexity of information increase, an LLM may identify patterns or relationships that are not immediately obvious. However, these suggestions should not automatically be treated as reliable predictions. Unexpected outputs, inconsistent reasoning and sensitivity to prompt changes are all possibilities that need to be considered.

> To manage this, I continue to provide the model with the complete historical input-output information, previous best-performing observations and clear search constraints. I also validate every proposed query against the actual objective-function output rather than relying solely on the reasoning behind the suggestion.

3. What trade-offs between cost, robustness and performance are shaping your strategy now?
> At this stage, I believe consistency and reliability are more important than generating a large number of suggestions.

> Providing the complete historical dataset and detailed instructions improves the context available to the LLM, but longer prompts also increase token consumption and computational cost. There is therefore a balance between providing sufficient information and avoiding unnecessary complexity.

> I have also found that relying on a single optimisation strategy across all eight functions is not particularly effective. We have experimented with Expected Improvement (EI), Probability of Improvement (PI) and Upper Confidence Bound (UCB), supported by Gaussian Process modelling.

> Our results have encouraged me to select strategies according to the behaviour of individual functions rather than applying the same approach everywhere. I would rather use a more controlled and explainable approach than sacrifice reliability simply to obtain more varied suggestions.

4. How do you balance predictable optimisation with the risk of sudden but uneven emergent capabilities?
> My preference is to retain a structured optimisation process while remaining open to alternative approaches when the results suggest that a change is necessary.

> Throughout the capstone, I have maintained the cumulative dataset and evaluated every new submission against the best previously observed output. This provides a consistent way of measuring progress, even when individual experiments do not produce improvements.

> At the same time, I do not want to become overly dependent on historical patterns. An unexplored region may contain better opportunities, particularly for functions where repeated attempts have produced limited improvements.

> Going forward, I intend to maintain a balance between exploiting promising regions and exploring alternative possibilities. I will continue using the LLM as a reasoning and coding assistant, while relying on the actual objective-function feedback and GP-based optimisation process to assess whether a proposed strategy is successful.

**Overall reflection:**

> This exercise has reinforced my understanding that scaling, additional context and more sophisticated prompting are useful only when they contribute to better decisions. The important part is knowing when to retain an existing strategy, when to refine it and when to explore a different direction.


### Capstone 12.1–20.1 — Cumulative Analysis and Results (Weeks 1–9)

> **Purpose:** Consolidate the actual outputs from the original observations and Weeks 1–9, assess cumulative best-observed performance, and record the function-wise strategy evidence available for planning Module 21.1 (Week 10).

> All eight functions are maximisation problems: a higher output is better, including when outputs are negative. “Best observed” does not mean the global optimum is known.


### Week 09 - Analysis

#### 1. Nine-week output history

> All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations.

| Function | Initial best | W1 — 12.1 | W2 — 13.1 | W3 — 14.1 | W4 — 15.1 | W5 — 16.1 | W6 — 17.1 | W7 — 18.1 | W8 — 19.1 | W9 — 20.1 | Best observed through Week 9 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `5.803315472230092e-13` | `6.956728776334654e-13` | `6.956728776334654e-13` | Week 9 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6011504336952722` | `0.6115327417692014` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.02130365500639359` | `-0.022008779393223096` | `-0.013898556666118583` | Week 7 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.3541934403247926` | `0.4918725441689067` | `0.5015103143906221` | Week 5 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5931.056863459192` | `6045.060192983037` | `6045.060192983037` | Week 9 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.33452830903563097` | `-0.4855003884904683` | `-0.33452830903563097` | Week 8 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.2382263170725434` | `2.2448460219898605` | `2.2448460219898605` | Week 9 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.924381` | `9.929735` | `9.929735` | Week 9 |

## 2. Week 9 submission and comparison

| Function | Week 9 submitted input | Strategy allocation | Week 9 output | Best before Week 9 | Week 9 result |
|---|---|---|---:|---:|---|
| F1 | `[0.49820000, 0.64620000]` | PI | `6.956728776334654e-13` | `5.803315472230092e-13` | New cumulative best |
| F2 | `[0.70280000, 0.92740000]` | EI | `0.6115327417692014` | `0.6898318809204292` | No new cumulative best |
| F3 | `[0.48950000, 0.60850000, 0.37750000]` | UCB | `-0.022008779393223096` | `-0.013898556666118583` | No new cumulative best |
| F4 | `[0.38120000, 0.38530000, 0.42150000, 0.42450000]` | EI | `0.4918725441689067` | `0.5015103143906221` | No new cumulative best |
| F5 | `[0.99200000, 0.94200000, 0.98700000, 0.91700000]` | EI | `6045.060192983037` | `5931.056863459192` | New cumulative best |
| F6 | `[0.42600000, 0.21100000, 0.73600000, 0.66600000, 0.12600000]` | PI | `-0.4855003884904683` | `-0.33452830903563097` | No new cumulative best |
| F7 | `[0.09600000, 0.04300000, 0.56100000, 0.25600000, 0.35600000, 0.47100000]` | EI | `2.2448460219898605` | `2.2382263170725434` | New cumulative best |
| F8 | `[0.14500000, 0.12500000, 0.17000000, 0.05000000, 0.96000000, 0.45000000, 0.33000000, 0.47000000]` | UCB | `9.929735` | `9.9271901204439` | New cumulative best |

#### 3. Week 9 interpretation

> Week 9 established **four new cumulative best-observed outputs**:

- **F1 (PI):** improved from `5.803315472230092e-13` (Week 8) to `6.956728776334654e-13`.
- **F5 (EI):** improved from `5931.056863459192` (Week 8) to `6045.060192983037`, extending its recent sequence of new bests across Weeks 7, 8 and 9.
- **F7 (EI):** improved from `2.2382263170725434` (Week 8) to `2.2448460219898605`.
- **F8 (UCB):** improved from `9.9271901204439` (Week 4) to `9.929735`, establishing a new best after several weeks without exceeding the Week 4 result.

> F2, F3, F4 and F6 did not exceed their previous cumulative bests. F4's Week 9 result (`0.4918725441689067`) was close to its Week 5 best (`0.5015103143906221`), but did not surpass it. For F6, the Week 9 result was lower than the Week 8 best; because this is a maximisation problem, `-0.33452830903563097` remains better than `-0.4855003884904683`.

#### 4. Acquisition strategy record and interpretation

### Week 9 allocation (Module 20.1)

- **PI:** F1 and F6.
- **EI:** F2, F4, F5 and F7.
- **UCB:** F3 and F8.
- **New cumulative bests:** F1 under PI; F5 and F7 under EI; F8 under UCB.
- PI did not establish a new best for F6; EI did not establish new bests for F2 or F4; UCB did not establish a new best for F3.

> In this particular allocation, EI produced two new bests from four assigned functions, while PI and UCB each produced one new best from two assigned functions. These counts are descriptive only. The functions differ in dimensionality and response behaviour, and the allocation was not a controlled comparison. They do not demonstrate that EI is universally superior.

> The strategy evidence available in the records is incomplete for some earlier weeks. The Week 8 and Week 9 allocations are explicitly documented; acquisition labels for earlier weeks should not be retrospectively inferred where they are absent. The function-level performance classifications below therefore describe observed optimisation progress, not a definitive causal ranking of EI, PI and UCB.

## 5. Cumulative best-observed summary after Week 9

| Function | Best observed output | Source | Week 9 established new best? |
|---|---:|---|---|
| F1 | `6.956728776334654e-13` | Week 9 | Yes |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.013898556666118583` | Week 7 | No |
| F4 | `0.5015103143906221` | Week 5 | No |
| F5 | `6045.060192983037` | Week 9 | Yes |
| F6 | `-0.33452830903563097` | Week 8 | No |
| F7 | `2.2448460219898605` | Week 9 | Yes |
| F8 | `9.929735` | Week 9 | Yes |

## 6. Cumulative strategy performance snapshot — entering Week 10

> **Classification is provisional and reflects recent best-observed progress, not proof that a particular acquisition function caused the result.** Green indicates encouraging recent progress; amber indicates mixed or inconsistent progress requiring review; red is reserved for a sustained pattern of weak progress supported by sufficient evidence. On the current record, no function is assigned red solely on the basis of one unsuccessful weekly query.

| Function | Recent evidence | Week 9 strategy | Performance status | Current interpretation / next action |
|---|---|---|---|---|
| F1 | New bests in Weeks 8 and 9 | PI | 🟢 Green | Retain PI provisionally; review local region and GP posterior before the next query. |
| F2 | Best remains Week 2; Week 9 improved over Week 8 but not the cumulative best | EI | 🟠 Amber | Review the best-known region and posterior; consider whether the search region or acquisition settings need adjustment. |
| F3 | Best remains Week 7; Weeks 8 and 9 did not improve it | UCB (Week 9); PI (Week 8) | 🟠 Amber | Reassess the model fit, uncertainty and candidate region; do not label either strategy ineffective from two observations alone. |
| F4 | Best remains Week 5; Week 9 moved close to that value | EI | 🟠 Amber | Preserve the Week 5 best point; investigate the nearby high-performing region and verify acquisition scores. |
| F5 | Three consecutive new bests in Weeks 7–9 | EI | 🟢 Green | Retain EI provisionally and refine around the recent high-performing region; monitor for a plateau. |
| F6 | Week 8 set a new best; Week 9 regressed from it | PI (Week 9); UCB (Week 8) | 🟠 Amber | Keep the Week 8 best as incumbent; review whether the next query should return to its neighbourhood or explore elsewhere. |
| F7 | New bests in Weeks 6–9, including Weeks 8 and 9 | EI | 🟢 Green | Retain EI provisionally; improvements are continuing but smaller, so monitor for diminishing gains. |
| F8 | Week 9 set a new best after Weeks 5–8 failed to exceed the Week 4 best | UCB | 🟢 Green | Treat UCB as promising based on this result; validate whether the Week 9 region offers further improvement. |

### Interpretation of the colour classification

- **Green (F1, F5, F7, F8):** recent new bests provide encouraging evidence. This does not prove the current acquisition strategy is optimal.
- **Amber (F2, F3, F4, F6):** progress is mixed or the cumulative best has not recently been improved. These functions need closer review, not automatic abandonment of the current strategy.
- **Red:** none assigned at this stage. We should reserve red for repeated underperformance supported by the full history and strategy attribution, rather than overreacting to an individual result.

## 7. Strategy evolution log

| Review area | Evidence through Week 9 | Decision entering Week 10 |
|---|---|---|
| Preserve successful approaches | EI has accompanied successive new bests for F5 and recent new bests for F7. PI accompanied new bests for F1 in Weeks 8 and 9. UCB accompanied a new best for F8 in Week 9. | Retain these as function-specific working hypotheses, then validate using the fitted GP and acquisition scores. |
| Reassess mixed results | F2, F3, F4 and F6 did not establish new bests in Week 9. F4 nevertheless approached its incumbent best. | Review each function separately; avoid a blanket strategy change. |
| Improve evidence quality | Week 8 and Week 9 strategy allocations are documented, but some earlier weekly strategy labels are not available in the cumulative record. | Record acquisition function, parameters, model/kernel settings and selected candidate for every remaining submission. |
| Avoid overclaiming | The weekly allocation is not a controlled head-to-head experiment; functions have different dimensions and response surfaces. | Describe results as observed associations, not causal proof of acquisition-function superiority. |

## 8. Implications and plan for Week 10 — Module 21.1

1. Use the full cumulative dataset for every GP fit; do not train only on the most recent weekly submissions.
2. Retain EI as the current working strategy for F5 and F7, and PI for F1, subject to checking the posterior and acquisition landscape rather than repeating coordinates mechanically.
3. Treat UCB as a promising current hypothesis for F8 after its Week 9 improvement; verify the candidate region and UCB exploration parameter.
4. Reassess F2, F3, F4 and F6 individually. In particular, preserve the best-known observations and compare candidate regions using posterior mean, uncertainty and acquisition values.
5. From Week 10 onward, record strategy choice and settings for every function, as well as whether the output exceeded the previous best.
6. Keep the green/amber/red classification provisional and update it only after actual portal results are available. Do not force a red label without sustained evidence.

## 9. Data integrity and tracking rules

- Every original observation and every weekly input/output pair is retained in chronological order in the cumulative dataset.
- Week 9 inputs and outputs in this analysis are the values reported in the portal confirmation.
- Best-observed values are updated only when the new output is strictly higher; for negative values, the less-negative value is better.
- Best observed does not mean global optimum.
- Missing historical acquisition labels are not guessed. Week 8 and Week 9 allocations are recorded where documented.
- Strategy classifications are descriptive and provisional; the current records do not constitute a controlled comparison of EI, PI and UCB.



