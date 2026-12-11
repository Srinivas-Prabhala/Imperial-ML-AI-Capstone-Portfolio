## **Capstone — Week 11 - Module 22.1 (Unsupervised Learning-Part 1 - Clustering Techniques)**

### Capstone - Week 10 — Module 21.1 update

> Week 10 actual portal inputs and outputs have been appended chronologically for all eight functions. The record retains every original observation and all ten weekly submissions. Updated observation totals: F1 20, F2 20, F3 25, F4 40, F5 30, F6 30, F7 40 and F8 50.

> All eight functions are maximisation problems. Week 10 established four new cumulative best-observed outputs: F1, F5, F7 and F8. Functions F2, F3, F4 and F6 did not exceed their previous cumulative bests. F4 and F6 improved over their Week 9 outputs but remained below their respective incumbent bests. These are best-observed values, not verified global optima.

### Week 11 — Module 22.1 update

> Week 11 actual portal inputs and outputs have been appended chronologically for all eight functions. The record retains every original observation and all eleven weekly submissions. Updated observation totals: F1 21, F2 21, F3 26, F4 41, F5 31, F6 31, F7 41 and F8 51.

> All eight functions are maximisation problems. Week 11 established four new cumulative best-observed outputs: F4, F5, F7 and F8. F2 and F3 improved relative to their Week 10 outputs but did not exceed their earlier cumulative bests. F1 and F6 did not improve on their Week 10 results. These are best-observed values, not verified global optima.


## Stage 2: Required Capstone Component 22.1 — Refining Strategies for the Black-Box Optimisation Challenge
#### Refining Strategies for the Black-Box Optimisation Challenge
 

> Part 1: Strategy and submission of the eleventh round of queries
- For the eleventh round, I used the cumulative observations from the original datasets and Modules 12.1–21.1 to guide the next set of queries. My approach continued to use Gaussian Process (GP) regression to model each black-box function and an acquisition function to select the next candidate.

- I retained the Matérn 5/2 kernel and the established GP configuration, including alpha=1e-8, normalize_y=True and two optimiser restarts. Candidate selection was performed from a pool of 120,000 points, subject to the existing minimum-distance constraint of 0.003 from previously evaluated observations. I used function-specific random seeds to maintain reproducibility.

- For this round, I used three acquisition functions only: Expected Improvement (EI), Probability of Improvement (PI) and Upper Confidence Bound (UCB). I selected the acquisition function separately for each objective function, based on its historical results and the intended balance between exploration and exploitation.

|Function|	Acquisition function|	Week 11 query|
|----|----|----|
|F1|	PI|	0.631292-0.870550|
|F2|	EI|	0.684401-0.917053|
|F3|	UCB|	0.493795-0.588118-0.380301|
|F4|	EI|	0.407808-0.353960-0.407484-0.347106|
|F5|	EI|	0.995664-0.995065-0.997707-0.903420|
|F6|	PI|	0.644945-0.311618-0.161606-0.727004-0.328306|
|F7|	EI|	0.173407-0.152632-0.162208-0.243017-0.351330-0.558677|
|F8|	UCB|0.001469-0.080014-0.190690-0.149904-0.740013-0.491259-0.153685-0.891356|


> Rationale for the acquisition allocation

- Expected Improvement (EI) — F2, F4, F5 and F7: I used EI to balance the possibility of improving on the current best observation with the uncertainty represented by the GP model. F4 had previously established a strong incumbent in Week 5, while F5 and F7 had shown encouraging recent progress. F2 required further investigation because its best result remained from Week 2.

- Probability of Improvement (PI) — F1 and F6: I used PI to investigate the probability of exceeding the current best observation. These functions had established incumbents that I wanted to explore further, although their recent results suggested that candidate selection needed careful reassessment.

- Upper Confidence Bound (UCB) — F3 and F8: I used UCB to retain an explicit exploration component. F3 had not improved on its Week 7 incumbent in several subsequent rounds, while F8 had been producing progressively better results and warranted further exploration of its promising region.

- The acquisition settings were kept consistent with the implementation: EI and PI used xi=0.01, while UCB used kappa=2.0.

- These queries were selected as model-guided candidates, not as guaranteed improvements. The actual objective-function outputs would determine whether the candidates improved the cumulative results.

#### **Part 2: Reflection on my strategy**

**1. How have patterns in my outputs influenced my subsequent decisions?**

> The cumulative results have shown that the eight functions behave quite differently, and I have therefore avoided applying one identical strategy to every function.

> A few patterns have been particularly important:

> F1: The best result improved progressively in Weeks 8, 9 and 10, reaching 7.6889291971285e-13. The Week 11 result, however, was substantially lower. This reinforces the importance of retaining the incumbent rather than assuming that a newly selected candidate will improve it.

> F2: Its best result remains the Week 2 output of 0.6898318809204292. Although Week 11 improved on Week 10, it did not surpass the incumbent. This indicates that further investigation of the high-performing region is required.

> F3: Its best result remains -0.013898556666118583 from Week 7. Week 11 improved on the Week 10 output, but did not establish a new best. Since this is a maximisation problem, the less-negative result is better.

> F4: Week 11 produced 0.6017912810818484, surpassing the previous best of 0.5015103143906221 from Week 5. This is a significant improvement in the cumulative record.

> F5: Week 11 achieved 6917.275350873758, exceeding the Week 10 incumbent of 6102.735570024084. The function has continued to produce strong improvements in its recent rounds.

> F6: Its best result remains -0.33452830903563097 from Week 8. The Week 11 result was lower than the Week 10 result, suggesting that the selected candidate did not improve the current search position.

> F7: Week 11 achieved 2.444720341293392, extending the sequence of new best observations recorded from Weeks 6 to 11.

> F8: Week 11 achieved 9.9499807908769, improving on its previous best of 9.9297404. Although the improvement is relatively small, it is still a new cumulative best.

> Overall, four functions — F4, F5, F7 and F8 — established new cumulative bests in Week 11. F2 and F3 improved relative to Week 10 but did not exceed their earlier bests, while F1 and F6 did not improve.

> These patterns have encouraged me to retain function-specific acquisition strategies and use the complete historical dataset when making subsequent decisions.

**2. How are my acquisition-function decisions reflecting what I have learned about balancing exploration and exploitation?**
> My strategy has evolved from simply trying to improve the latest observed output to considering both the GP model's predicted performance and its uncertainty.

> The three acquisition functions used in this experiment provide different ways of managing this balance:

> EI considers the expected magnitude of improvement over the current best. It offers a practical balance between exploring uncertain areas and exploiting regions with promising predicted values.

> PI focuses on the probability of exceeding the current best. It is useful when the objective is to identify candidates that have a reasonable chance of improvement, although it does not directly account for the magnitude of that improvement.

> UCB incorporates both the GP posterior mean and uncertainty through its exploration parameter. This allows the search to consider candidates that may not have the highest predicted mean but have greater uncertainty and potential.

> The Week 11 results provide some encouraging evidence: three of the four EI-assigned functions, one of the two UCB-assigned functions, and neither of the PI-assigned functions established a new cumulative best.

> However, I would not interpret this as proof that EI is superior to UCB or PI. The functions have different dimensions and response characteristics, and the allocation was not a controlled comparison. I will use these results as evidence for further investigation rather than as a definitive ranking of the acquisition functions.

**3. Which statistics or computational techniques have proven less effective, and how might I adjust them?**
> One important observation from the cumulative results is that a candidate can improve on the immediately preceding output without improving on the best result achieved over the entire experiment.

> F2 and F3 illustrate this distinction in Week 11. Both improved relative to Week 10, but neither surpassed its historical incumbent. F6 provides another example where the new candidate performed below the previous week's result.

> This suggests that selecting candidates based only on the acquisition score is not sufficient to guarantee an improvement in the actual objective function.

> The three acquisition functions used in this experiment were EI, PI and UCB. I did not implement or evaluate Max-value Entropy Search (MES) or Thompson Sampling in the Week 11 submissions, so I have not included either in the assessment of the results.

> I would therefore focus on the following adjustments:

> Review the GP posterior mean and uncertainty around the best-known region rather than relying exclusively on the selected acquisition maximum.

> Examine the acquisition parameter settings, particularly xi for EI and PI and kappa for UCB, where the posterior evidence suggests that the exploration–exploitation balance needs adjustment.

> Continue using the full cumulative dataset rather than relying on a small selection of recent observations.

> Retain the existing minimum-distance constraint to avoid selecting candidates that are too close to previously evaluated points, while checking that it does not unnecessarily exclude useful local candidates.

> I would not discard any of the three acquisition functions based on a small number of unsuccessful queries. The objective is to improve the selection process using the accumulated evidence, not to make a strategy change simply because one round did not produce a new best.

**4. In what ways do visualisations help identify trends and guide the optimisation process?**
> Visualisations can provide a useful complementary view of the numerical results. However, I have primarily relied on the cumulative input/output tables, GP predictions and acquisition-function calculations in the current implementation. I have not produced or used a separate set of posterior or acquisition-function plots for this round, so I would not claim that visual patterns influenced the Week 11 selections.

> The numerical records nevertheless provide a clear basis for identifying trends, including the successive improvements in F5 and F7, the recovery in F2 and F3, and the lack of improvement in F1 and F6.

> For subsequent rounds, I would consider introducing the following diagnostic visualisations:

> Observed output versus iteration: to show the progress of each function and identify when new cumulative bests are established.

> GP posterior mean and uncertainty: to understand where the model predicts promising outcomes and where uncertainty remains high.

> Acquisition-function profiles: to inspect why EI, PI or UCB assigns higher scores to particular candidate regions.

> Observed points against predicted values: to assess whether the GP model is representing the observed function behaviour adequately.

> For the higher-dimensional functions, a simple two-dimensional plot would not represent the complete search space. I would therefore use carefully selected pairwise slices or projections, while clearly identifying that these show only part of the underlying multidimensional landscape. Such plots would complement, rather than replace, the full-dimensional numerical analysis.

**5. If I were to repeat the experiment, what changes or additional steps would I take to improve my strategy?**
> If I were to repeat the experiment, I would retain the overall GP-based Bayesian optimisation framework but introduce a more systematic diagnostic process before committing to each new query.

> My improvements would include:

> More explicit model diagnostics: Review the GP posterior mean, predictive uncertainty and acquisition scores before selecting the next candidate. This would provide a clearer explanation of why a particular point was selected.

> Function-specific acquisition tuning: Continue evaluating EI, PI and UCB separately for each function rather than assuming that one acquisition strategy will perform equally well across all eight functions.

> Improved visual diagnostics: Introduce posterior and acquisition-function plots where they provide meaningful insight, particularly for understanding local refinement and exploration.

> Stronger experiment tracking: Maintain a consistent record of the training observations, kernel configuration, acquisition parameters, candidate-selection constraints, selected inputs and actual portal outputs.

> Incumbent-based evaluation: Evaluate every new result against both the immediately preceding output and the best result observed across the complete experiment. This distinction is essential in a maximisation problem.

> The experience so far has demonstrated that Bayesian optimisation is an iterative process. A Gaussian Process provides an estimate of the underlying function and its uncertainty, while the acquisition function guides the next evaluation. The actual result then becomes new evidence for updating the model and selecting subsequent candidates.

> I would continue with this approach, using the eleven weeks of observations to make increasingly informed, function-specific decisions rather than treating each weekly submission as an independent exercise.


###  Capstone 12.1–22.1 — Cumulative Analysis and Results (Weeks 1–11)

#### 1. Eleven-week output history

All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations.

| Function | Initial best | W1 — 12.1 | W2 — 13.1 | W3 — 14.1 | W4 — 15.1 | W5 — 16.1 | W6 — 17.1 | W7 — 18.1 | W8 — 19.1 | W9 — 20.1 | W10 — 21.1 | W11 — 22.1 | Best observed through Week 11 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `5.803315472230092e-13` | `6.956728776334654e-13` | `7.6889291971285e-13` | `-3.8099768844226043e-41` | `7.6889291971285e-13` | Week 10 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6011504336952722` | `0.6115327417692014` | `0.5972726399569299` | `0.6193588596082606` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.02130365500639359` | `-0.022008779393223096` | `-0.03071458290599969` | `-0.029667181637644265` | `-0.013898556666118583` | Week 7 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.3541934403247926` | `0.4918725441689067` | `0.49468938206876745` | `0.6017912810818484` | `0.6017912810818484` | Week 11 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5931.056863459192` | `6045.060192983037` | `6102.735570024084` | `6917.275350873758` | `6917.275350873758` | Week 11 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.33452830903563097` | `-0.4855003884904683` | `-0.41415025220881585` | `-1.019454583870667` | `-0.33452830903563097` | Week 8 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.2382263170725434` | `2.2448460219898605` | `2.2512914404139366` | `2.444720341293392` | `2.444720341293392` | Week 11 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.924381` | `9.929735` | `9.9297404` | `9.9499807908769` | `9.9499807908769` | Week 11 |

#### 2. Week 11 submission and comparison

| Function | Week 11 submitted input | Acquisition function | Week 11 output | Best before Week 11 | Week 11 result |
|---|---|---|---:|---:|---|
| F1 | `[0.63129200, 0.87055000]` | PI | `-3.8099768844226043e-41` | `7.6889291971285e-13` | No improvement over Week 10 |
| F2 | `[0.68440100, 0.91705300]` | EI | `0.6193588596082606` | `0.6898318809204292` | Higher than Week 10; no new cumulative best |
| F3 | `[0.49379500, 0.58811800, 0.38030100]` | UCB | `-0.029667181637644265` | `-0.013898556666118583` | Higher than Week 10; no new cumulative best |
| F4 | `[0.40780800, 0.35396000, 0.40748400, 0.34710600]` | EI | `0.6017912810818484` | `0.5015103143906221` | New cumulative best |
| F5 | `[0.99566400, 0.99506500, 0.99770700, 0.90342000]` | EI | `6917.275350873758` | `6102.735570024084` | New cumulative best |
| F6 | `[0.64494500, 0.31161800, 0.16160600, 0.72700400, 0.32830600]` | PI | `-1.019454583870667` | `-0.33452830903563097` | No improvement over Week 10 |
| F7 | `[0.17340700, 0.15263200, 0.16220800, 0.24301700, 0.35133000, 0.55867700]` | EI | `2.444720341293392` | `2.2512914404139366` | New cumulative best |
| F8 | `[0.00146900, 0.08001400, 0.19069000, 0.14990400, 0.74001300, 0.49125900, 0.15368500, 0.89135600]` | UCB | `9.9499807908769` | `9.9297404` | New cumulative best |

#### 3. Week 11 interpretation

Week 11 established **four new cumulative best-observed outputs**:

- **F4:** improved from `0.49468938206876745` in Week 10 to `0.6017912810818484`.
- **F5:** improved from `6102.735570024084` to `6917.275350873758`.
- **F7:** improved from `2.2512914404139366` to `2.444720341293392`.
- **F8:** improved from `9.9297404` to `9.9499807908769`.

F2 and F3 improved relative to their Week 10 outputs, but neither exceeded its earlier cumulative best. F1 and F6 did not improve over Week 10. For F1, the Week 11 result was substantially below its Week 10 incumbent. F6 also declined relative to Week 10 and remained below its Week 8 incumbent.

#### 4. Acquisition strategy record and interpretation

#### Week 11 allocation (Module 22.1)

- **Expected/recorded acquisition allocation:** PI for F1 and F6; EI for F2, F4, F5 and F7; UCB for F3 and F8.
- **New cumulative bests:** F4, F5, F7 and F8.
- **Descriptive strategy outcome:** EI-assigned functions F4, F5 and F7 each established new cumulative bests, while F2 did not. UCB-assigned F8 established a new best while F3 did not. Neither PI-assigned function established a new best.

These are descriptive results for this single weekly allocation, not evidence that one acquisition function is generally superior. The eight functions differ in dimensionality and response behaviour, and the weekly allocation is not a controlled head-to-head experiment. Strategy attribution is limited to the allocation recorded for Week 11.

#### 5. Cumulative best-observed summary after Week 11

| Function | Best observed output | Source | Week 11 established new best? |
|---|---:|---|---|
| F1 | `7.6889291971285e-13` | Week 10 | No |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.013898556666118583` | Week 7 | No |
| F4 | `0.6017912810818484` | Week 11 | Yes |
| F5 | `6917.275350873758` | Week 11 | Yes |
| F6 | `-0.33452830903563097` | Week 8 | No |
| F7 | `2.444720341293392` | Week 11 | Yes |
| F8 | `9.9499807908769` | Week 11 | Yes |

#### 6. Cumulative strategy performance snapshot — entering Week 12

**Classification is provisional and reflects recent best-observed progress, not proof that a particular acquisition function caused the result.** Green indicates encouraging recent progress; amber indicates mixed or inconsistent progress requiring review; red is reserved for a sustained pattern of weak progress supported by sufficient evidence.

| Function | Recent evidence | Week 11 strategy | Performance status | Current interpretation / next action |
|---|---|---|---|---|
| F1 | Week 10 remains the cumulative best; Week 11 output fell substantially | PI | 🟠 Amber | Retain the Week 10 incumbent. Re-examine the GP posterior and acquisition landscape before selecting another candidate. |
| F2 | Week 2 remains the cumulative best; Week 11 recovered relative to Week 10 but did not reach the incumbent | EI | 🟠 Amber | Review the incumbent region and compare posterior mean, uncertainty and EI scores. |
| F3 | Week 7 remains the cumulative best; Week 11 improved over Week 10 but remained below the incumbent | UCB | 🟠 Amber | Review the best-known region and uncertainty profile; do not infer UCB failure from one result. |
| F4 | New cumulative best in Week 11, surpassing the Week 5 incumbent | EI | 🟢 Green | Preserve the Week 11 point and inspect its local posterior region for further refinement. |
| F5 | New cumulative best in Week 11, extending the improving sequence | EI | 🟢 Green | Continue function-specific refinement while monitoring whether gains begin to plateau. |
| F6 | Week 8 remains best; Week 11 declined relative to Week 10 | PI | 🟠 Amber | Keep the Week 8 incumbent; review its neighbourhood alongside alternative exploratory candidates. |
| F7 | New cumulative best in Week 11, extending the sequence of weekly bests from Weeks 6–11 | EI | 🟢 Green | Progress is continuing; monitor diminishing returns and avoid repeating coordinates mechanically. |
| F8 | New cumulative best in Week 11, following the Week 9 and Week 10 bests | UCB | 🟢 Green | Preserve the incumbent and check whether the local region is approaching a plateau. |

#### Interpretation of the colour classification

- **Green (F4, F5, F7, F8):** each established a new cumulative best in Week 11. This is encouraging function-level progress, not proof that EI or UCB is optimal.
- **Amber (F1, F2, F3, F6):** no new cumulative best was established. F2 and F3 did recover relative to Week 10, while F1 and F6 declined. These functions need individual review, not automatic abandonment of an acquisition strategy.
- **Red:** none assigned. A single unsuccessful result is insufficient to justify a red classification.

### 7. Strategy evolution log

| Review area | Evidence through Week 11 | Decision entering Week 12 |
|---|---|---|
| Preserve successful function-level progress | F4, F5, F7 and F8 established new bests in Week 11. | Retain these incumbents and inspect their local posterior and acquisition landscapes before the next query. |
| Reassess mixed results | F1 and F6 declined relative to Week 10. F2 and F3 improved relative to Week 10 but remained below earlier incumbents. | Review each function separately; distinguish recovery relative to the previous query from a new cumulative best. |
| Review acquisition evidence | Week 11 allocation is recorded: PI for F1/F6, EI for F2/F4/F5/F7, UCB for F3/F8. | Compare observed outcomes with each function's posterior mean, uncertainty and acquisition scores. Avoid treating one week's allocation as a controlled strategy comparison. |
| Maintain reproducibility | Week 11 scripts used a Matérn 5/2 Gaussian Process, `alpha=1e-8`, `normalize_y=True`, two optimizer restarts, a 120,000-point candidate pool, minimum candidate distance 0.003, and function-specific random seeds based on 2001. EI/PI used `xi=0.01`; UCB used `kappa=2.0`. | Continue recording acquisition settings, GP model configuration, candidate selection constraints and actual portal outputs for every function. |

#### 8. Implications and plan for Week 12 — Module 23.1

1. Use the complete cumulative dataset, including all original observations and Weeks 1–11, for every GP fit.
2. Preserve the Week 11 incumbents for F4, F5, F7 and F8; use posterior mean, uncertainty and acquisition scores to decide whether to refine locally or explore elsewhere.
3. For F1 and F6, retain their earlier cumulative bests and investigate why the Week 11 candidates performed below the incumbents.
4. For F2 and F3, account for their recovery relative to Week 10 without mistaking it for a new cumulative best.
5. Record the acquisition function and parameters, GP kernel/model settings, candidate constraints, selected candidate and actual portal output for each function.
6. Reassess the provisional green/amber classifications only after Week 12 portal results are available.

#### 9. Data integrity and tracking rules

- Every original observation and every weekly input/output pair is retained in chronological order in the cumulative dataset.
- Week 11 inputs and outputs are the values supplied from the Module 22.1 submission record.
- Week 11 acquisition allocations are recorded as PI for F1/F6, EI for F2/F4/F5/F7 and UCB for F3/F8.
- Best-observed values are updated only when the new output is strictly higher; for negative values, the less-negative value is better.
- Best observed does not mean global optimum.
- Strategy interpretations are descriptive; the records do not constitute a controlled comparison of EI, PI and UCB.


