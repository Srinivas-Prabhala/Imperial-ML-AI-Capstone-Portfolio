# Capstone week 13 - Module 24.1 (Reinforcement Learning) — Cumulative Analysis and Results (Weeks 1–13)

- How has your understanding of the exploration-exploitation trade-off evolved with increasing data? How did you balance taking risks by exploring new strategies versus exploiting those that had proven effective?
> As the dataset grew, I became more deliberate about deciding when to refine a promising region and when to explore another one. Each portal result was useful, even when it did not improve the best-observed output: it showed how that particular query performed and became another observation for the Gaussian Process (GP). I also learned to distinguish the best result observed so far from the unknown global optimum.

> I increasingly chose acquisition strategies by function rather than applying one method everywhere. For F5, new bests were recorded in each round from Weeks 6–11. EI was documented for Weeks 6–9 and Week 11; Week 10’s acquisition allocation is unverified. This history supported trying EI again in the final round, without attributing every improvement in the sequence to EI. The Week 12 LogEI result was much lower than the incumbent, but that single result does not prove LogEI caused the decline. For F7, EI produced repeated improvements and LogEI produced a new best in Week 12. For F8, UCB accompanied new bests in Weeks 9, 11 and 12. These histories supported using LogEI for F7 and UCB for F8 in the final round.

> My final allocation was PI for F1; UCB for F2, F3, F6 and F8; EI for F4 and F5; and LogEI for F7. I used UCB to encourage exploration where progress had stalled or uncertainty remained a concern, and retained improvement-focused methods where the history offered evidence of productive refinement. Since each function received only one query per round, these results are evidence for function-specific choices, not a controlled comparison proving that one acquisition function is universally better. The Week 13 scores will show how the final queries performed.

- As you look back at your final iterations, how did the nature of feedback influence your optimisation process? Can you relate this to how RL agents adjust their reward expectations or update their Q-values?
> The portal’s actual output—not the model’s prediction—was the decisive feedback. After each evaluation, I compared the result with the best previously observed value, added the input-output pair to the cumulative dataset, and used the updated GP to guide the next query. Because the objectives are maximisation problems, a less-negative result is better when outputs are negative.

> This resembles an RL agent updating its expectations after receiving a reward, or revising action values such as Q-values. The comparison is an analogy, though: my process did not calculate Q-values or learn a policy from state-action transitions. The GP updated its predictions and uncertainty about a black-box function, and an acquisition function used that information to select a candidate.

- Think about the AlphaGo Zero case study. How does your iterative improvement reflect the idea of self-play or autonomous learning? Did your process resemble model-free trial and error or model-based learning?

> AlphaGo Zero improved by playing games against itself and using game outcomes and search results to train its policy and value network. Its self-play created new experience for later training, guided by Monte Carlo Tree Search. The original paper Links to an external site.and DeepMind’s overview Links to an external site.describe this iterative process.

> My capstone had a similar feedback loop: each new evaluation informed the next decision. But it was not self-play—the portal’s objective function supplied the feedback. My approach is better described as model-based optimisation because a GP surrogate represented the unknown objective and its uncertainty before each query. It was not model-free trial and error, though each actual portal result still tested the model’s recommendation.

- How could RL strategies be applied to enhance exploration efficiency, mitigate over-exploration, speed up convergence and manage optimization risk?
> An adaptive exploration bonus could encourage the search to investigate uncertain regions early, then reduce that bonus as the model becomes better informed. UCB and Thompson Sampling offer ways to account for uncertainty, while a trust region around strong observations could limit unproductive jumps. Reward normalisation would help when objective outputs differ greatly in scale.

> Risk could also be managed by tracking uncertainty and convergence warnings, keeping every historical result, and treating model recommendations as candidates rather than guarantees. For expensive evaluations, a cost-aware strategy could reserve queries for points with a reasonable chance of improving the incumbent or providing useful information. These ideas could make later searches more efficient without eliminating exploration entirely.


### Week 13 - Analysis
#### 1. Thirteen-week output history

> All weekly values below are actual portal outputs. “Initial best” refers to the best among the original observations.

| Function | Initial best | W1 — 12.1 | W2 — 13.1 | W3 — 14.1 | W4 — 15.1 | W5 — 16.1 | W6 — 17.1 | W7 — 18.1 | W8 — 19.1 | W9 — 20.1 | W10 — 21.1 | W11 — 22.1 | W12 — 23.1 | W13 — 24.1 | Best observed through Week 13 | Source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `1.1626016641555951e-13` | `6.9457066084231195e-15` | `5.803315472230092e-13` | `6.956728776334654e-13` | `7.6889291971285e-13` | `-3.8099768844226043e-41` | `-3.501502e-30` | `1.4888416114551438e-29` | `7.6889291971285e-13` | Week 10 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.5816397734360063` | `0.5464105429090778` | `0.6011504336952722` | `0.6115327417692014` | `0.5972726399569299` | `0.6193588596082606` | `0.526653302` | `0.5950223875108493` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.05039186626748979` | `-0.013898556666118583` | `-0.02130365500639359` | `-0.022008779393223096` | `-0.03071458290599969` | `-0.029667181637644265` | `-0.075413455` | `-0.008857110391011853` | `-0.008857110391011853` | Week 13 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `-1.0703836216030136` | `-1.9074904006450626` | `0.3541934403247926` | `0.4918725441689067` | `0.49468938206876745` | `0.6017912810818484` | `0.460261803` | `-0.26542374670932345` | `0.6017912810818484` | Week 11 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3943.6050439300657` | `5833.796207374595` | `5931.056863459192` | `6045.060192983037` | `6102.735570024084` | `6917.275350873758` | `1157.760224` | `158.11644236425093` | `6917.275350873758` | Week 11 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.40462988169177844` | `-0.9835920364008406` | `-0.33452830903563097` | `-0.4855003884904683` | `-0.41415025220881585` | `-1.019454583870667` | `-1.208383717` | `-0.417564300048055` | `-0.33452830903563097` | Week 8 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.9019469938623517` | `2.1493219927147833` | `2.2382263170725434` | `2.2448460219898605` | `2.2512914404139366` | `2.444720341293392` | `2.788734991` | `1.6913971153606657` | `2.788734991` | Week 12 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.758517416988` | `9.9196469963289` | `9.924381` | `9.929735` | `9.9297404` | `9.9499807908769` | `9.961928287` | `9.9029841504601` | `9.961928287` | Week 12 |

#### 2. Week 13 submission and comparison

| Function | Dimensions | Week 13 submitted input | Acquisition method | Week 13 output | Best before Week 13 | Week 13 result |
|---|---:|---|---|---:|---:|---|
| F1 | 2 | `0.787568-0.754775` | PI | `1.4888416114551438e-29` | `7.6889291971285e-13` | No new cumulative best |
| F2 | 2 | `0.719388-0.913228` | UCB | `0.5950223875108493` | `0.6898318809204292` | No new cumulative best |
| F3 | 3 | `0.470300-0.601478-0.393461` | UCB | `-0.008857110391011853` | `-0.013898556666118583` | New cumulative best |
| F4 | 4 | `0.458108-0.343782-0.432584-0.393151` | EI | `-0.26542374670932345` | `0.6017912810818484` | No new cumulative best |
| F5 | 4 | `0.001737-0.003153-0.081281-0.987866` | EI | `158.11644236425093` | `6917.275350873758` | No new cumulative best |
| F6 | 5 | `0.365629-0.158600-0.764420-0.685687-0.095513` | UCB | `-0.417564300048055` | `-0.33452830903563097` | No new cumulative best |
| F7 | 6 | `0.006517-0.101678-0.024822-0.426679-0.343838-0.626474` | LogEI | `1.6913971153606657` | `2.788734991` | No new cumulative best |
| F8 | 8 | `0.101583-0.145266-0.130728-0.448564-0.868995-0.519151-0.153558-0.688642` | UCB | `9.9029841504601` | `9.961928287` | No new cumulative best |

All eight submitted input vectors were checked against the generated Week 13 candidates. Coordinates and order match at the portal's six-decimal precision.

#### 3. Week 13 interpretation

Week 13 established **one new cumulative best-observed output**, for F3:

- **F3:** improved from `-0.013898556666118583` (Week 7) to `-0.008857110391011853` (Week 13). Since this is a maximisation objective, the less-negative result is better.

The other seven functions did not exceed their prior cumulative incumbents:

- **F1:** Week 10 remains best; Week 13 was higher than some recent values but far below the incumbent.
- **F2:** Week 2 remains best; Week 13 did not exceed that result.
- **F4:** Week 11 remains best; Week 13 was below both that incumbent and the Week 12 result.
- **F5:** Week 11 remains best after new bests in each of Weeks 6–11. Week 13's EI result of `158.11644236425093` was below its incumbent; the selected point is far from the historically strong high-coordinate incumbent region. This is a poor observed query, not proof that EI is generally unsuitable.
- **F6:** Week 8 remains best; Week 13 did not improve on the incumbent.
- **F7:** Week 12 remains best; Week 13's LogEI result did not continue the weekly improvement sequence from Weeks 6–12.
- **F8:** Week 12 remains best; Week 13's UCB result was lower than the incumbent.

Across this week's allocation, UCB yielded one new best among four assigned functions; PI, EI and LogEI yielded none in this round. The functions and their landscapes differ, and each received one evaluation, so these outcomes are descriptive and do not establish that one acquisition method caused or would generally produce better results.

#### 4. Acquisition strategy record and interpretation

### Week 13 allocation (Module 24.1)

- **PI:** F1.
- **EI:** F4 and F5.
- **UCB:** F2, F3, F6 and F8.
- **LogEI:** F7.

##### Observed outcomes

- **PI:** F1 did not establish a new cumulative best.
- **EI:** neither F4 nor F5 established a new cumulative best.
- **UCB:** F3 established a new cumulative best; F2, F6 and F8 did not.
- **LogEI:** F7 did not establish a new cumulative best.

These are descriptive outcomes from one weekly evaluation per function, not controlled head-to-head comparisons. PI prioritises the probability of exceeding a target improvement, EI weights that probability by the size of expected improvement, and UCB combines posterior mean with an uncertainty bonus. LogEI evaluates EI in the log domain to improve numerical stability; it does not represent a fundamentally different exploration policy in exact arithmetic. An acquisition's result also depends on the quality and fit of its Gaussian Process surrogate.

#### 5. Cumulative best-observed summary after Week 13

| Function | Best observed output | Source | Week 13 established new best? |
|---|---:|---|---|
| F1 | `7.6889291971285e-13` | Week 10 | No |
| F2 | `0.6898318809204292` | Week 2 | No |
| F3 | `-0.008857110391011853` | Week 13 | Yes |
| F4 | `0.6017912810818484` | Week 11 | No |
| F5 | `6917.275350873758` | Week 11 | No |
| F6 | `-0.33452830903563097` | Week 8 | No |
| F7 | `2.788734991` | Week 12 | No |
| F8 | `9.961928287` | Week 12 | No |

#### 6. Function-level observations for the final capstone review

| Function | Evidence through Week 13 | Week 13 method | Considerations for final reporting and reproducibility |
|---|---|---|---|
| F1 | Week 10 incumbent remains best; Weeks 11–13 were far below it. | PI | Keep the Week 10 incumbent. Report that recent candidates did not improve it; do not infer from one PI query that PI is unsuitable. |
| F2 | Week 2 incumbent remains best; Week 13 improved on Week 12 but not the incumbent. | UCB | Compare the incumbent region with later observations and discuss model-fit diagnostics before drawing conclusions. |
| F3 | Week 13 established a new best, replacing the Week 7 incumbent. | UCB | Highlight the improvement while noting that the fitted GP length scale reached its lower bound, which cautions against overconfidence in the surrogate's ranking. |
| F4 | Week 11 incumbent remains best; Weeks 12 and 13 did not improve it. | EI | Preserve the Week 11 incumbent and describe the two later outcomes without attributing them solely to EI. |
| F5 | Week 11 incumbent remains best after six successive weekly improvements in Weeks 6–11; Weeks 12–13 were lower. | EI | EI accompanied new bests in Weeks 6–9 and Week 11; Week 10’s acquisition allocation is unverified. This supports EI as a useful option for F5, but does not attribute the full Week 6–11 sequence to it.. Retain the Week 11 best and describe Week 13 as one unsuccessful query; do not treat one result as a general verdict on EI. |
| F6 | Week 8 incumbent remains best; Weeks 9–13 have not surpassed it. | UCB | Retain the incumbent and discuss the repeated non-improvements alongside GP fit diagnostics. |
| F7 | Bests were recorded weekly from Weeks 6–12; Week 13 did not improve on Week 12. | LogEI | Preserve the Week 12 best. The latest result suggests that the improvement sequence did not continue this round, not that LogEI caused the earlier gains or is now invalid. |
| F8 | New bests in Weeks 9–12; Week 13 UCB did not surpass Week 12. | UCB | Preserve the Week 12 incumbent and note the latest non-improvement and upper-bound length-scale fit. |

#### 7. GP diagnostics and reproducibility

The Week 13 candidate-generation record used a Matérn 5/2 Gaussian Process, `alpha=1e-8`, `normalize_y=True`, two optimizer restarts, a 120,000-point uniform candidate pool over `[0, 0.999999]`, minimum Euclidean distance 0.003 from observed inputs, and function-specific seeds based on `2001 + function_id`. EI and PI used `xi=0.01`; UCB used `kappa=2.0`. The LogEI script used its documented log-domain calculation.

The fitted length scales for F2, F3 and F6 reached the configured lower bound; F1 and F8 reached an upper bound. F4, F5 and F7 remained within the configured bounds. Boundary fits can indicate that the fitted surrogate is constrained by the selected search range and reduce confidence in its posterior mean, uncertainty and acquisition ranking. Candidate recommendations are model-guided proposals, not guarantees.

#### 8. Data integrity and tracking rules

- Every original observation and every weekly input/output pair is retained in chronological order in the cumulative dataset.
- Week 13 inputs and actual portal outputs are appended for all eight functions.
- All eight functions are maximisation problems; for negative outputs, the less-negative value is better.
- Best-observed values are updated only when an output is strictly higher.
- Best observed does not mean global optimum.
- Acquisition labels describe the method allocated to the submitted query; they do not establish causal superiority.
- Missing historical acquisition labels are not inferred retrospectively.
- Keep all valid portal evaluations in the cumulative dataset, including non-improving results.

#### 9. Overall capstone takeaways

1. The cumulative record contains **279 observations**: F1 23, F2 23, F3 28, F4 43, F5 33, F6 33, F7 43 and F8 53.
2. Week 13 added one new cumulative best, for F3; all prior incumbents remain best for the other seven functions.
3. F5 established new bests in each round from Weeks 6–11. EI was documented in Weeks 6–9 and Week 11; Week 10’s acquisition allocation is unverified. Weeks 12 and 13 produced lower results than the Week 11 best under LogEI and EI, respectively. Report these as observed results without attributing the full Week 6–11 sequence to EI..
4. F7 and F8 retained their Week 12 incumbents. Week 13's LogEI and UCB proposals did not improve them.
5. Compare methods cautiously: functions differ, evaluations are sequential, and the GP diagnostics include boundary fits. Weekly results are not a controlled comparison of acquisition functions.
6. For the final GitHub project, preserve the cumulative data, acquisition implementation and parameters, GP/kernel diagnostics, selected candidates, and actual portal outputs so the workflow can be reproduced and audited.

> The cumulative dataset preserves the full row-level record; this analysis provides the matching weekly summary and interpretation.


