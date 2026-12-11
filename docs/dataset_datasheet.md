# Black-Box Optimisation Dataset Datasheet

## Dataset overview

This datasheet describes the eight black-box functions used in the Imperial BBO capstone, the supplied starting observations, and the best observed input/output recorded through Week 13 (Module 24.1). Every function was treated as a maximisation problem: a higher portal output is better, including when the output is negative.

The project dataset contains 175 supplied initial observations and 104 weekly portal evaluations (eight functions across thirteen weeks), for 279 observations in total. The function-level tables below summarise the baseline and final best observations; the complete initial tables are in [Initial data points by function](../data/initial/Initial_data_points_by_function.md), the row-level consolidated dataset is [all_observations.csv](../data/cumulative/all_observations.csv), and the weekly cumulative Markdown records are in [data/cumulative](../data/cumulative/).

The scenario descriptions below come from the supplied course function descriptions. They provide context for the exercise; they should not be read as confirmation of the hidden benchmark's actual internal mechanism. The best recorded point is the best observed value in the available sample, not a verified global maximum.

## Function 1 — F1 (2 input dimensions)

**Function Description** Detection of likely contamination sources in a two-dimensional area, where readings are strongest near a source. The description frames optimisation as tuning detection parameters.

**Initial data.** 10 supplied observations. The initial best was input [0.73102363, 0.73299988], output 7.710875115e-16.

**Best observed through Week 13.** Input [0.49860000, 0.64660000], output 7.6889291971285e-13 (Week 10, Module 21.1).

## Function 2 — F2 (2 input dimensions)

**Function Description** A black-box model returning a log-likelihood score. The supplied description notes possible noise and local optima; the project observations alone do not establish the degree of noise or the full landscape.

**Initial data.** 10 supplied observations. The initial best was input [0.70263656, 0.92656420], output 0.611205216.

**Best observed through Week 13.** Input [0.70200000, 0.92700000], output 0.6898318809204292 (Week 2, Module 13.1).

## Function 3 — F3 (3 input dimensions)

**Function Description** Testing combinations of three compounds in a drug-discovery example, with adverse reactions represented by a transformed objective. In this maximisation task, less-negative and therefore higher outputs are better.

**Initial data.** 15 supplied observations. The initial best was input [0.49258141, 0.61159319, 0.34017639], output -0.034835313.

**Best observed through Week 13.** Input [0.470300, 0.601478, 0.393461], output -0.008857110391011853 (Week 13, Module 24.1).

## Function 4 — F4 (4 input dimensions)

**Function Description** Tuning four hyperparameters for a model approximating costly warehouse product-placement calculations. The supplied description notes a dynamic objective and possible local optima.

**Initial data.** 30 supplied observations. The initial best was input [0.57776561, 0.42877174, 0.42582587, 0.24900741], output -4.025542282.

**Best observed through Week 13.** Input [0.40780800, 0.35396000, 0.40748400, 0.34710600], output 0.6017912810818484 (Week 11, Module 22.1).

## Function 5 — F5 (4 input dimensions)

**Function Description** Maximising the yield of a four-variable chemical process. The supplied description characterises the example as typically unimodal; the sampled project data do not independently prove that the hidden function has a single peak.

**Initial data.** 20 supplied observations. The initial best was input [0.22418902, 0.84648049, 0.87948418, 0.87851568], output 1088.859618196.

**Best observed through Week 13.** Input [0.99566400, 0.99506500, 0.99770700, 0.90342000], output 6917.275350873758 (Week 11, Module 22.1).

## Function 6 — F6 (5 input dimensions)

**Function Description** A five-input recipe example scored across several qualities and costs. The supplied description explains why outputs may be negative; the optimisation objective remains maximisation, so values closer to or above zero are better than more-negative values.

**Initial data.** 20 supplied observations. The initial best was input [0.72818610, 0.15469257, 0.73255167, 0.69399651, 0.05640131], output -0.714264948.

**Best observed through Week 13.** Input [0.42500000, 0.21000000, 0.73500000, 0.66500000, 0.12500000], output -0.33452830903563097 (Week 8, Module 19.1).

## Function 7 — F7 (6 input dimensions)

**Function Description** Tuning six machine-learning hyperparameters to maximise a performance score. The course description gives examples of possible hyperparameters, but their exact correspondence to the hidden inputs is not established here.

**Initial data.** 30 supplied observations. The initial best was input [0.05789554, 0.49167222, 0.24742222, 0.21811844, 0.42042833, 0.73096984], output 1.364968304.

**Best observed through Week 13.** Input [0.115165, 0.144665, 0.342473, 0.333843, 0.366557, 0.607234], output 2.788734991 (Week 12, Module 23.1).

## Function 8 — F8 (8 input dimensions)

**Function Description** An eight-dimensional black-box objective with unknown internal mechanics. The supplied description suggests hyperparameter tuning as one possible analogy and notes the challenge of searching a higher-dimensional space.

**Initial data.** 40 supplied observations. The initial best was input [0.05644741, 0.06595555, 0.02292868, 0.03878647, 0.40393544, 0.80105533, 0.48830701, 0.89308498], output 9.598482003.

**Best observed through Week 13.** Input [0.157733, 0.206295, 0.151462, 0.184772, 0.773321, 0.613979, 0.222459, 0.935999], output 9.961928287 (Week 12, Module 23.1).

## Data structure and limitations

> Each observation pairs one input vector with the portal output for the corresponding function. The initial Markdown file preserves the original tables and identifies each initial best. The cumulative Markdown records preserve the dataset as it stood after each weekly submission. The consolidated CSV stores one observation per row, with input coordinates in input_1 through input_8, unused coordinates blank, and fields for function, dimensions, week, module, output and best-so-far status.

> The project used a small, fixed evaluation budget: thirteen portal queries per function after the supplied starting observations. The functions also differ in dimensionality and output scale, so their numeric values should be compared within a function, not against one another. Repeated evaluations were not organised as a controlled noise-measurement study. The available sample therefore cannot establish a function's global shape, true optimum, or repeatability at all inputs. Results document observed performance and the decisions made from limited evidence.

> For a historical strategy timeline, see [Strategy history](strategy_history.md). For the optimisation workflow and its intended use and limitations, see [Model card](model_card.md).
