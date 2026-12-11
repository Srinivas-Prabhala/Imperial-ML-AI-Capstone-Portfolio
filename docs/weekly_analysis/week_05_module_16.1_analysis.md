# **Capstone Week_05 - Module 16.1 (Neural Networks & Deep Learning - Part 2)**

### Module 16.1 Submission 

**1. Hierarchical Feature Learning**
> Neural networks learn hierarchical representations by progressively transforming input data through multiple layers. Initial layers identify simple patterns, while deeper layers combine these into increasingly complex representations. This allows networks to identify relationships and patterns that may not be explicitly defined by humans. In complex optimisation problems, this capability is valuable because the model can identify non-linear relationships and interactions between input variables.

**2. AlexNet and ImageNet**
> AlexNet's success in the 2012 ImageNet competition demonstrated the significant potential of deep convolutional neural networks for image recognition. Its performance was driven by a combination of deeper architectures, GPU-based computation, ReLU activation functions, dropout and large-scale training data. This achievement accelerated the adoption of deep learning and established neural networks as a powerful approach to solving complex problems involving large datasets.

**3. Network Depth, Complexity and Training Efficiency**
> Increasing network depth enables a model to learn more complex patterns and hierarchical representations. However, deeper networks can introduce challenges such as vanishing gradients, overfitting, increased computational requirements and longer training times. Techniques such as ReLU activations, batch normalisation, dropout, residual connections and appropriate optimisation algorithms help address these challenges. The objective is to balance model complexity with generalisation and computational efficiency.

**4. Neural Network Building Blocks**
> The fundamental components of a neural network include input features, weights, biases, activation functions, hidden layers and an output layer. During training, the network generates predictions through forward propagation, calculates the error using a loss function, and uses backpropagation to calculate gradients. An optimiser then updates the weights and biases to minimise the loss. During inference, the trained network uses the learned parameters to generate predictions without updating them.

**5. PyTorch versus TensorFlow**
> PyTorch and TensorFlow are widely used deep learning frameworks. PyTorch provides a flexible, Python-oriented development experience with dynamic computation graphs, making experimentation, debugging and custom model development convenient. TensorFlow provides a comprehensive ecosystem for model development, deployment and production-scale applications, including tools such as TensorFlow Serving and TensorFlow Lite. Both frameworks support a wide range of deep learning applications. The choice depends on project requirements, development preferences, deployment infrastructure and operational constraints.

**6. Applications of Deep Learning in Sports Analytics**
> Giovanni Liotta's discussion highlighted that applying deep learning in professional sports involves more than achieving high predictive accuracy. Applications include player tracking, performance analysis, injury prediction, tactical evaluation and game strategy optimisation. These systems must operate reliably under real-time computational constraints and handle incomplete, noisy and domain-specific data.

> The Sport Dojo example demonstrated that existing cloud-based computer vision services can accelerate experimentation, but models developed for professional football may not automatically generalise to youth football. Domain-specific data and context can therefore justify more specialised solutions.

> This perspective also changes how I evaluate the BBO challenge. A meaningful benchmark is more useful than considering an output score in isolation. Progress should be measured against previous best results, while also considering improvement per query, robustness and consistency. A single high-performing observation does not necessarily demonstrate that the optimisation strategy is reliable. Equally, a new query can provide useful information about the function landscape even when it does not improve the current maximum.

> Therefore, successful optimisation should balance exploitation of promising regions with exploration of uncertain areas. The value of a query lies not only in the output it produces but also in how effectively it improves subsequent decisions.

**Conclusion**
> Neural networks provide powerful capabilities for identifying complex patterns, while practical applications demonstrate the importance of reliability, appropriate benchmarks and domain-specific performance. These principles reinforce the importance of evaluating the BBO strategy through both optimisation results and the quality of information gained from each query.



## Capstone 12.1–16.1 — Cumulative Reference and Results (Weeks 1–5)

### 3. Comparative performance and best-observed results

### Table A — Consolidated output history

> All values are actual outputs returned by the portal. A higher output is better because each function is a maximisation problem.

| Function | Initial Best | Week 1 — 12.1 | Week 2 — 13.1 | Week 3 — 14.1 | Week 4 — 15.1 | Week 5 — 16.1 | Best Observed So Far | Source of Best |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | `4.041191330288987e-13` | Week 5 |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | `0.6898318809204292` | Week 2 |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | `-0.027375645` | Week 1 |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | `0.5015103143906221` | Week 5 |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | `3099.5731007238273` | Week 4 |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | `-0.544254458` | Week 1 |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | `1.8049588843273305` | Week 4 |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | `9.9271901204439` | Week 4 |

### Table B — Cumulative comparison and weekly observation

> This table keeps each submission's actual output in chronological order and states whether the latest submission established a new best. The “Observation” column compares the latest output against the best result available before that submission.

| Function | Initial Best | Week 1 Submission | Week 2 Submission | Week 3 Submission | Week 4 Submission | Week 5 Submission | Observation after Week 5 |
|---|---:|---:|---:|---:|---:|---:|---|
| F1 | `7.710875115e-16` | `7.709397205e-16` | `7.831503688340229e-16` | `6.645996433858816e-16` | `7.513867685425327e-16` | `4.041191330288987e-13` | Week 5 established a new cumulative best. |
| F2 | `0.611205216` | `0.285861592` | `0.6898318809204292` | `0.5049697900139412` | `0.5961208295769431` | `0.6499212492519839` | Week 2 remains the best. |
| F3 | `-0.034835313` | `-0.027375645` | `-0.04203023683299714` | `-0.030219649713843423` | `-0.04984046491433152` | `-0.39820064255788024` | Week 1 remains the best. |
| F4 | `-4.025542282` | `-4.063231731` | `-4.029703746081889` | `-3.996827359512991` | `-0.15082358590214495` | `0.5015103143906221` | Week 5 established a new cumulative best. |
| F5 | `1088.859618196` | `1321.761858822` | `1086.8252773616248` | `1188.461508503612` | `3099.5731007238273` | `1386.8955477749887` | Week 4 remains the best. |
| F6 | `-0.714264948` | `-0.544254458` | `-0.6064718141181631` | `-0.645207543215409` | `-1.2018003679754843` | `-1.1616262389136862` | Week 1 remains the best. |
| F7 | `1.364968304` | `1.308406238` | `1.3602095790970847` | `1.4063113239014837` | `1.8049588843273305` | `1.0997446993412787` | Week 4 remains the best. |
| F8 | `9.598482003` | `9.6093` | `9.5989221` | `9.6004534` | `9.9271901204439` | `9.8365785047729` | Week 4 remains the best. |


### Evaluation summary after Week 5

- **New bests in Week 5:** F1 and F4.
- **Best remains from Week 2:** F2.
- **Best remains from Week 1:** F3 and F6.
- **Best remains from Week 4:** F5, F7 and F8.
> Week 5 established two new best observed outputs. The other six submissions did not exceed their previous bests. All weekly observations remain in the record, including results that did not establish a new best. These observations guide subsequent queries but do not prove that a global optimum has been found.

### Week 4 — Module 15.1 observations

> Week 4 established new best observed outputs for F4, F5, F7 and F8. F4 improved from the previous best of approximately -3.996827 to -0.150824; because the objective is maximisation, this is a substantial improvement despite the output remaining negative. F5 increased from 1321.761859 to 3099.573101. F7 improved from 1.406311 to 1.804959, and F8 improved from 9.609300 to 9.927190.

> F1, F2, F3 and F6 did not exceed their previous best observed outputs. In particular, F1 and F2 returned lower values than their Week 2 bests; F3 remained below its Week 1 best; and F6 returned a lower value than its Week 1 best. The next query-selection decisions should use the full cumulative input-output history and the Gaussian Process and acquisition-function approach applied in the preceding round. The records identify best observed values only; they do not establish that any global optimum has been found.

### Week 5 — Module 16.1 observations

> Week 5 established new best observed outputs for F1 and F4. F1 increased from its previous best of `7.831503688340229e-16` (Week 2) to `4.041191330288987e-13`. F4 improved from `-0.15082358590214495` (Week 4) to `0.5015103143906221`, moving from a negative output to a positive one.

> F2 improved relative to Week 4, from `0.5961208295769431` to `0.6499212492519839`, but did not exceed its Week 2 best of `0.6898318809204292`. F6 also improved slightly relative to Week 4, from `-1.2018003679754843` to `-1.1616262389136862`, but remained below its Week 1 best of `-0.544254458`.

> F3, F5, F7 and F8 returned lower outputs than their respective previous bests. F5 returned `1386.8955477749887`, below its Week 4 best of `3099.5731007238273`. F7 returned `1.0997446993412787`, below its Week 4 best of `1.8049588843273305`. F8 returned `9.8365785047729`, below its Week 4 best of `9.9271901204439`. F3 returned `-0.39820064255788024`, below its Week 1 best of `-0.027375645`.

> The Week 5 acquisition-function allocation was PI for F1 and F2, UCB for F3 and F6, and EI for F4, F5, F7 and F8. The two new cumulative bests came from F1 (PI) and F4 (EI). PI also improved F2 relative to Week 4 without exceeding its historical best. UCB did not establish a new cumulative best for either F3 or F6; F6 did, however, improve relative to its Week 4 output. EI established a new cumulative best for F4, while the Week 5 outputs for F5, F7 and F8 were below their Week 4 bests.

> These results provide evidence for reviewing the acquisition-function choices in the next round, but one week's outcomes are not sufficient to establish that any acquisition function is consistently superior. The next strategy should be based on the full cumulative input-output history and, where available, the GP posterior and acquisition scores. The records identify best observed values only; they do not establish that any global optimum has been found.

### 4. Week 1 query-selection rationale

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

### 5. Initial reflection — Capstone 12.1 (Week 1)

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

### 4. Tracking rule for future weeks

> For each new submission: (1) retain the original dataset unchanged; (2) record the submitted query and its returned output; (3) append the new input–output pair to a working cumulative dataset only after the output is available; (4) update the best observed input/output only when the new output is higher; and (5) record the reason for the next query. Keep the submission history so earlier decisions are never lost.


