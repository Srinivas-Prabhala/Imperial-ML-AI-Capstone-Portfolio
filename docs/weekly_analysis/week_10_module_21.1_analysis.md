## **Capstone 21.1 — Week 10 Cumulative Dataset (including original observations and Weeks 1–10)**

### Capstone Component week 10 - Module 21.1 (Transperancy & Interpretability): Refining your strategies for the black-box optimisation challenge - Section A

1. Reasoning behind the Round 10 submission

> My approach to the tenth round was guided by the cumulative observations from the previous nine rounds and the objective of improving the best-observed values across the eight unknown functions.

> Gaussian Process modelling and the acquisition functions EI, PI and UCB had been used in earlier rounds. The available Week 10 records do not establish which acquisition function selected each submitted input, so I cannot attribute the Week 10 results to a specific acquisition function.

> The three acquisition functions considered were Expected Improvement (EI), Probability of Improvement (PI) and Upper Confidence Bound (UCB). EI was used to balance exploration and exploitation, PI to focus on the probability of improving the current best observation, and UCB to account for predictive uncertainty.

> The Week 9 results informed the subsequent strategy. Four functions achieved new cumulative best values during that round: F1, F5, F7 and F8. This reinforced the decision to retain a function-specific approach rather than assume that one acquisition function would perform equally well across all functions.

2. Transparency and reproducibility
> My decision-making process is documented through cumulative datasets, weekly query inputs, corresponding portal outputs and records of the best-observed values.

> The acquisition-function allocation and strategy used in Week 9 are also documented. A researcher reviewing these records can follow the general optimisation process and examine the submitted inputs and portal outputs. However, the available Week 10 records are not sufficient to reproduce the exact candidate selection.

> However, complete historical GP configurations and acquisition-function allocations are not consistently available for every earlier round. Recording the kernel choices, model parameters, acquisition-function settings and random seeds consistently would further improve reproducibility.

3. Assumptions underlying the strategy
> One important assumption is that the Gaussian Process surrogate provides a sufficiently representative approximation of the underlying objective function based on the available observations.

> The approach also assumes that the historical observations provide useful information for identifying promising regions of the search space.

> These assumptions can influence the results. If the observations do not adequately represent the underlying function landscape, the surrogate may produce inaccurate predictions or underestimate uncertainty. This could cause the acquisition function to select less effective query locations.

4. Data gaps and unexplored regions
> The dataset contains observations collected through sequential query selection. Consequently, the sampling distribution is not uniform across the search space.

> Regions that previously appeared promising may have received more attention, while other regions remain relatively unexplored. This is particularly relevant for higher-dimensional functions, where the available evaluations represent only a small proportion of the possible search space.

> The differences in input dimensionality across F1–F8 also make consistent exploration challenging.

> These limitations mean that the cumulative dataset should be interpreted as a record of sequential optimisation rather than comprehensive coverage of the underlying functions.

5. Limitations of the approach
> The main limitation is the restricted number of objective-function evaluations available for each function. This constrains the ability of the GP surrogate to represent complex or irregular function landscapes, particularly as dimensionality increases.

> The sequential nature of Bayesian optimisation can also introduce sampling bias, as previous query decisions influence subsequent model predictions and acquisition choices.

> Furthermore, the best-observed value should not be interpreted as a verified global optimum. Although EI, PI and UCB provide different mechanisms for balancing exploration and exploitation, their effectiveness depends on the quality of the surrogate model and the characteristics of each function.

> Overall, the exercise demonstrated the importance of maintaining cumulative observations, adapting acquisition strategies to individual functions and documenting the reasoning behind optimisation decisions. Further improvements in model-configuration tracking and systematic evaluation would strengthen the transparency, reproducibility and generalisability of the approach.


## Capstone 12.1–21.1 — Cumulative Analysis and Results (Weeks 1–10)

### 1. Ten-week output history

> All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations.

| Function | Initial best | W1 — 12.1 | W2 — 13.1 | W3 — 14.1 | W4 — 15.1 | W5 — 16.1 | W6 — 17.1 | W7 — 18.1 | W8 — 19.1 | W9 — 20.1 | W10 — 21.1 | Best observed through Week 10 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `5.803315472230092e-13` | `6.956728776334654e-13` | `7.6889291971285e-13` | `7.6889291971285e-13` | Week 10 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6011504336952722` | `0.6115327417692014` | `0.5972726399569299` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.02130365500639359` | `-0.022008779393223096` | `-0.03071458290599969` | `-0.013898556666118583` | Week 7 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.3541934403247926` | `0.4918725441689067` | `0.49468938206876745` | `0.5015103143906221` | Week 5 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5931.056863459192` | `6045.060192983037` | `6102.735570024084` | `6102.735570024084` | Week 10 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.33452830903563097` | `-0.4855003884904683` | `-0.41415025220881585` | `-0.33452830903563097` | Week 8 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.2382263170725434` | `2.2448460219898605` | `2.2512914404139366` | `2.2512914404139366` | Week 10 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.924381` | `9.929735` | `9.9297404` | `9.9297404` | Week 10 |

### 2. Week 10 submission and comparison

| Function | Week 10 submitted input | Strategy allocation | Week 10 output | Best before Week 10 | Week 10 result |
|---|---|---|---:|---:|---|
| F1 | `[0.49860000, 0.64660000]` | Not recorded | `7.6889291971285e-13` | `6.956728776334654e-13` | New cumulative best |
| F2 | `[0.70150000, 0.92600000]` | Not recorded | `0.5972726399569299` | `0.6898318809204292` | No new cumulative best |
| F3 | `[0.48910000, 0.60820000, 0.37820000]` | Not recorded | `-0.03071458290599969` | `-0.013898556666118583` | No new cumulative best |
| F4 | `[0.38080000, 0.38490000, 0.42280000, 0.42410000]` | Not recorded | `0.49468938206876745` | `0.5015103143906221` | Improved over Week 9; no new cumulative best |
| F5 | `[0.99300000, 0.94300000, 0.98800000, 0.91800000]` | Not recorded | `6102.735570024084` | `6045.060192983037` | New cumulative best |
| F6 | `[0.42400000, 0.20900000, 0.73400000, 0.66400000, 0.12400000]` | Not recorded | `-0.41415025220881585` | `-0.33452830903563097` | Improved over Week 9; no new cumulative best |
| F7 | `[0.09700000, 0.04400000, 0.56200000, 0.25700000, 0.35700000, 0.47200000]` | Not recorded | `2.2512914404139366` | `2.2448460219898605` | New cumulative best |
| F8 | `[0.14400000, 0.12400000, 0.16900000, 0.05100000, 0.96100000, 0.45100000, 0.33100000, 0.47100000]` | Not recorded | `9.9297404` | `9.929735` | New cumulative best |

> **Strategy allocation note:** The available Week 10 submission record contains the eight inputs and actual outputs, but does not identify the acquisition function assigned to each function. EI, PI or UCB labels have therefore not been inferred.

### 3. Week 10 interpretation

> Week 10 established **four new cumulative best-observed outputs**:

- **F1:** improved from `6.956728776334654e-13` (Week 9) to `7.6889291971285e-13`.
- **F5:** improved from `6045.060192983037` (Week 9) to `6102.735570024084`, extending its sequence of new bests across Weeks 7, 8, 9 and 10.
- **F7:** improved from `2.2448460219898605` (Week 9) to `2.2512914404139366`, continuing its sequence of new bests across Weeks 6–10.
- **F8:** improved marginally from `9.929735` (Week 9) to `9.9297404`.

> F2, F3, F4 and F6 did not exceed their previous cumulative bests. F4 improved from its Week 9 result (`0.4918725441689067`) to `0.49468938206876745`, moving closer to its Week 5 incumbent (`0.5015103143906221`) without surpassing it. F6 also improved over Week 9: `-0.41415025220881585` is higher than `-0.4855003884904683`, but remains below the Week 8 best of `-0.33452830903563097`. F2 and F3 did not improve over their Week 9 outputs.

### 4. Acquisition strategy record and interpretation

#### Week 10 allocation (Module 21.1)

- **Acquisition allocation:** Not recorded in the available Week 10 submission details.
- **New cumulative bests:** F1, F5, F7 and F8.
- **Strategy attribution:** Cannot be determined without the Week 10 EI/PI/UCB allocation.

> The Week 9 allocation remains documented as PI for F1 and F6; EI for F2, F4, F5 and F7; and UCB for F3 and F8. Those Week 9 assignments must not be carried forward or assumed to be the Week 10 assignments.

> The Week 10 results show four new bests, but without the corresponding acquisition labels they cannot be attributed to EI, PI or UCB. The strategy evidence available in the historical record is incomplete for some earlier weeks. Any comparisons between acquisition functions must remain descriptive and limited to weeks where the allocation is explicitly documented. The functions also differ in dimensionality and response behaviour, so these records are not a controlled head-to-head comparison.

### 5. Cumulative best-observed summary after Week 10

| Function | Best observed output | Source | Week 10 established new best? |
|---|---:|---|---|
| F1 | `7.6889291971285e-13` | Week 10 | Yes |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.013898556666118583` | Week 7 | No |
| F4 | `0.5015103143906221` | Week 5 | No |
| F5 | `6102.735570024084` | Week 10 | Yes |
| F6 | `-0.33452830903563097` | Week 8 | No |
| F7 | `2.2512914404139366` | Week 10 | Yes |
| F8 | `9.9297404` | Week 10 | Yes |

### 6. Cumulative strategy performance snapshot — entering Week 11

> **Classification is provisional and reflects recent best-observed progress, not proof that a particular acquisition function caused the result.** Green indicates encouraging recent progress; amber indicates mixed or inconsistent progress requiring review; red is reserved for a sustained pattern of weak progress supported by sufficient evidence. The Week 10 acquisition allocations are not available, so this snapshot describes function-level progress rather than Week 10 strategy performance.

| Function | Recent evidence | Week 10 strategy | Performance status | Current interpretation / next action |
|---|---|---|---|---|
| F1 | New bests in Weeks 8, 9 and 10 | Not recorded | 🟢 Green | Recent progress is continuing. Preserve the best-known region and verify the GP posterior and acquisition landscape before selecting the next point. |
| F2 | Best remains Week 2; Week 10 was below both Week 9 and the cumulative best | Not recorded | 🟠 Amber | Reassess the best-known region, model fit and candidate region; do not change strategy without reviewing posterior and acquisition evidence. |
| F3 | Best remains Week 7; Weeks 8–10 did not improve it | Not recorded | 🟠 Amber | Reassess the model fit, uncertainty and candidate region. Avoid treating three unsuccessful queries as proof that one acquisition function is ineffective. |
| F4 | Best remains Week 5; Week 10 improved over Week 9 and moved closer to the incumbent | Not recorded | 🟠 Amber | Preserve the Week 5 best point; investigate the nearby high-performing region and compare posterior mean, uncertainty and acquisition scores. |
| F5 | Four consecutive new bests in Weeks 7–10 | Not recorded | 🟢 Green | Recent progress is consistent. Continue function-specific refinement while monitoring whether gains begin to plateau. |
| F6 | Week 8 remains best; Week 10 recovered relative to Week 9 but did not exceed the incumbent | Not recorded | 🟠 Amber | Keep the Week 8 point as incumbent; review its neighbourhood alongside alternative exploratory candidates. |
| F7 | New bests in every week from Week 6 through Week 10 | Not recorded | 🟢 Green | Progress is continuing, with smaller incremental gains. Monitor diminishing returns and avoid repeating coordinates mechanically. |
| F8 | New bests in Weeks 9 and 10; Week 10 gain was marginal | Not recorded | 🟢 Green | The incumbent improved again, but the increment is very small. Check whether the local region is approaching a plateau and inspect uncertainty before the next query. |

### Interpretation of the colour classification

- **Green (F1, F5, F7, F8):** recent new bests provide encouraging evidence of continued progress. This does not prove that a particular acquisition strategy is optimal.
- **Amber (F2, F3, F4, F6):** progress is mixed or the cumulative best has not recently been improved. These functions need closer review, not automatic abandonment of the current strategy.
- **Red:** none assigned at this stage. Reserve red for repeated underperformance supported by the full history and documented strategy attribution, rather than reacting to an individual result.

### 7. Strategy evolution log

| Review area | Evidence through Week 10 | Decision entering Week 11 |
|---|---|---|
| Preserve successful function-level progress | F1, F5, F7 and F8 established new bests in Week 10. F5 and F7 have particularly consistent recent improvement sequences. | Retain the best-known observations and investigate their local regions using the full GP posterior and acquisition scores. Do not infer the Week 10 acquisition function from the result. |
| Reassess mixed results | F2 and F3 did not improve in Week 10. F4 and F6 improved over Week 9 but remained below their incumbents. | Review each function separately; distinguish recovery relative to the previous query from an actual new cumulative best. |
| Improve evidence quality | Week 10 inputs and outputs are recorded, but the acquisition allocation is not present in the available submission details. Earlier strategy labels are also incomplete for some weeks. | Record EI/PI/UCB, acquisition parameters, GP kernel and model settings, selected candidate and actual portal output for every function. |
| Avoid overclaiming | Four functions improved, but Week 10 acquisition labels are unavailable and the weekly allocations are not controlled head-to-head experiments. | Describe outcomes as observed optimisation progress. Do not claim causal superiority for EI, PI or UCB. |

### 8. Implications and plan for Week 11 — Module 22.1

1. Use the complete cumulative dataset for every GP fit; do not train only on the most recent weekly submissions.
2. Preserve the Week 10 incumbents for F1, F5, F7 and F8, and use posterior mean, uncertainty and acquisition values to determine whether to refine locally or explore elsewhere.
3. For F4 and F6, account for the Week 10 recovery relative to Week 9 while retaining their earlier cumulative bests as the benchmark.
4. Reassess F2 and F3 individually. Review model fit, candidate regions and acquisition scores before changing the search approach.
5. Record the acquisition function and its parameters for every function in Week 11, together with GP kernel/model settings and the selected candidate.
6. Continue updating the green/amber/red classification only after actual portal results are available. Keep the classification provisional and do not force a red label without sustained evidence.

### 9. Data integrity and tracking rules

- Every original observation and every weekly input/output pair is retained in chronological order in the cumulative dataset.
- Week 10 inputs and outputs in this analysis are the values supplied from the portal submission record.
- Week 10 acquisition labels are not available in the current record and have not been guessed.
- Best-observed values are updated only when the new output is strictly higher; for negative values, the less-negative value is better.
- Best observed does not mean global optimum.
- Missing historical acquisition labels are not inferred retrospectively. Week 9 allocation is retained only where explicitly documented.
- Strategy classifications are descriptive and provisional; the current records do not constitute a controlled comparison of EI, PI and UCB.
