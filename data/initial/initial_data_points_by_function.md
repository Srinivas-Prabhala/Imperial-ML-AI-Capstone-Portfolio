## 1. Initial input–output data by function

> Each function table preserves every original observation in its original row order chronologically. The initial best is marked in its existing row; it is not moved or duplicated. The `Input type` and `Observations` columns make each record traceable.

> All eight functions are maximisation problems: a higher output is better, even when values are negative. “Best observed” does not mean the global optimum is known.


### Function 1 
**Description:** 
> Detect likely contamination sources in a two-dimensional area, such as a radiation field, where only proximity yields a non-zero reading. The system uses Bayesian optimisation to tune detection parameters and reliably identify both strong and weak sources.

> 2 input dimensions; 10 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.31940389, 0.76295937]` | `1.322677040e-79` | Initial input | NA |
| 2 | `[0.57432921, 0.87989810]` | `1.033078238e-46` | Initial input | NA |
| 3 | `[0.73102363, 0.73299988]` | `7.710875115e-16` | Initial best observed input/output | Best among initial observations |
| 4 | `[0.84035342, 0.26473161]` | `3.341771008e-124` | Initial input | NA |
| 5 | `[0.65011406, 0.68152635]` | `-0.003606063` | Initial input | NA |
| 6 | `[0.41043714, 0.14755430]` | `-2.159249036e-54` | Initial input | NA |
| 7 | `[0.31269116, 0.07872278]` | `-2.089093270e-91` | Initial input | NA |
| 8 | `[0.68341817, 0.86105746]` | `2.535001154e-40` | Initial input | NA |
| 9 | `[0.08250725, 0.40348751]` | `3.606771190e-81` | Initial input | NA |
| 10 | `[0.88388983, 0.58225397]` | `6.229856468e-48` | Initial input | NA |


### Function 2
**Description:**
>  Imagine a black box, or a mystery ML model, that takes two numbers as input and returns a log-likelihood score. Your goal is to maximise that score, but each output is noisy, and depending on where you start, you might get stuck in a local optimum. To tackle this, you use Bayesian optimisation, which selects the next inputs based on what it has learned so far. It balances exploration with exploitation, making it well suited to noisy outputs and complex functions with many local peaks.

> 2 input dimensions; 10 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.66579958, 0.12396913]` | `0.538996119` | Initial input | NA |
| 2 | `[0.87779099, 0.77862750]` | `0.42058624` | Initial input | NA |
| 3 | `[0.14269907, 0.34900513]` | `-0.065623624` | Initial input | NA |
| 4 | `[0.84527543, 0.71112027]` | `0.293992912` | Initial input | NA |
| 5 | `[0.45464714, 0.29045518]` | `0.21496451` | Initial input | NA |
| 6 | `[0.57771284, 0.77197318]` | `0.02310555` | Initial input | NA |
| 7 | `[0.43816606, 0.68501826]` | `0.244619344` | Initial input | NA |
| 8 | `[0.34174959, 0.02869772]` | `0.038749015` | Initial input | NA |
| 9 | `[0.33864816, 0.21386725]` | `-0.013857618` | Initial input | NA |
| 10 | `[0.70263656, 0.92656420]` | `0.611205216` | Initial best observed input/output | Best among initial observations |


### Function 3 

**Description:**

> You’re working on a drug discovery project, testing combinations of three compounds to create a new medicine.Each experiment is stored in in a way, where each row lists the amounts of the three compounds used. After each experiment, you record the number of adverse reactions, stored in **output column** as a data point.Your goal is to minimise side effects; in this competition, it is framed as maximisation by optimising a transformed output (e.g. the negative of side effects).

> 3 input dimensions; 15 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.17152521, 0.34391687, 0.24873720]` | `-0.1121222` | Initial input | NA |
| 2 | `[0.24211446, 0.64407427, 0.27243281]` | `-0.08796286` | Initial input | NA |
| 3 | `[0.53490572, 0.39850092, 0.17338873]` | `-0.111414654` | Initial input | NA |
| 4 | `[0.49258141, 0.61159319, 0.34017639]` | `-0.034835313` | Initial best observed input/output | Best among initial observations |
| 5 | `[0.13462167, 0.21991724, 0.45820622]` | `-0.048007584` | Initial input | NA |
| 6 | `[0.34552327, 0.94135983, 0.26936348]` | `-0.110620913` | Initial input | NA |
| 7 | `[0.15183663, 0.43999062, 0.99088187]` | `-0.398925513` | Initial input | NA |
| 8 | `[0.64550284, 0.39714294, 0.91977134]` | `-0.113868515` | Initial input | NA |
| 9 | `[0.74691195, 0.28419631, 0.22629985]` | `-0.131460609` | Initial input | NA |
| 10 | `[0.17047699, 0.69703240, 0.14916943]` | `-0.094189561` | Initial input | NA |
| 11 | `[0.22054934, 0.29782524, 0.34355534]` | `-0.046947406` | Initial input | NA |
| 12 | `[0.66601366, 0.67198515, 0.24629530]` | `-0.105965036` | Initial input | NA |
| 13 | `[0.04680895, 0.23136024, 0.77061759]` | `-0.118048256` | Initial input | NA |
| 14 | `[0.60009728, 0.72513573, 0.06608864]` | `-0.036377828` | Initial input | NA |
| 15 | `[0.96599485, 0.86111969, 0.56682913]` | `-0.056758372` | Initial input | NA |


### Function 4 

**Description:**
> Address the challenge of optimally placing products across warehouses for a business with high online sales, where accurate calculations are costly and only feasible biweekly. To speed up decision-making, an ML model approximates these results within hours. The model has four hyperparameters to tune, and its output reflects the difference from the expensive baseline. Because the system is dynamic and full of local optima, it requires careful tuning and robust validation to find reliable, near-optimal solutions.

> 4 input dimensions; 30 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.89698105, 0.72562797, 0.17540431, 0.70169437]` | `-22.108287785` | Initial input | NA |
| 2 | `[0.88935640, 0.49958786, 0.53926886, 0.50878344]` | `-14.601396632` | Initial input | NA |
| 3 | `[0.25094624, 0.03369313, 0.14538002, 0.49493242]` | `-11.699932464` | Initial input | NA |
| 4 | `[0.34696206, 0.00625040, 0.76056361, 0.61302356]` | `-16.053765111` | Initial input | NA |
| 5 | `[0.12487118, 0.12977019, 0.38440048, 0.28707610]` | `-10.069633426` | Initial input | NA |
| 6 | `[0.80130271, 0.50023109, 0.70664456, 0.19510284]` | `-15.487082538` | Initial input | NA |
| 7 | `[0.24770826, 0.06044543, 0.04218635, 0.44132425]` | `-12.681684977` | Initial input | NA |
| 8 | `[0.74670224, 0.75709150, 0.36935306, 0.20656628]` | `-16.026399769` | Initial input | NA |
| 9 | `[0.40066503, 0.07257425, 0.88676825, 0.24384229]` | `-17.049234648` | Initial input | NA |
| 10 | `[0.62607060, 0.58675126, 0.43880578, 0.77885769]` | `-12.741765988` | Initial input | NA |
| 11 | `[0.95713529, 0.59764438, 0.76611385, 0.77620991]` | `-27.316396356` | Initial input | NA |
| 12 | `[0.73281243, 0.14524998, 0.47681272, 0.13336573]` | `-13.527648872` | Initial input | NA |
| 13 | `[0.65511548, 0.07239183, 0.68715175, 0.08151656]` | `-16.679115197` | Initial input | NA |
| 14 | `[0.21973443, 0.83203134, 0.48286416, 0.08256923]` | `-16.507158564` | Initial input | NA |
| 15 | `[0.48859419, 0.21196510, 0.93917791, 0.37619173]` | `-17.817999339` | Initial input | NA |
| 16 | `[0.16713049, 0.87655456, 0.21723954, 0.95980098]` | `-26.56182083` | Initial input | NA |
| 17 | `[0.21691119, 0.16608583, 0.24137226, 0.77006248]` | `-12.758324217` | Initial input | NA |
| 18 | `[0.38748784, 0.80453226, 0.75179548, 0.72382744]` | `-19.441557624` | Initial input | NA |
| 19 | `[0.98562189, 0.66693268, 0.15678328, 0.85653480]` | `-28.903273674` | Initial input | NA |
| 20 | `[0.03782483, 0.66485335, 0.16198218, 0.25392378]` | `-13.702746938` | Initial input | NA |
| 21 | `[0.68348638, 0.90277010, 0.33541983, 0.99948256]` | `-29.427091402` | Initial input | NA |
| 22 | `[0.17034731, 0.75695908, 0.27652049, 0.53123150]` | `-11.56574199` | Initial input | NA |
| 23 | `[0.85965692, 0.91959232, 0.20613873, 0.09779683]` | `-26.857786438` | Initial input | NA |
| 24 | `[0.28213837, 0.50598691, 0.53053084, 0.09630162]` | `-7.966775351` | Initial input | NA |
| 25 | `[0.32607578, 0.47236690, 0.45319200, 0.10588734]` | `-6.702089255` | Initial input | NA |
| 26 | `[0.94838936, 0.89451301, 0.85163782, 0.55219629]` | `-32.625660216` | Initial input | NA |
| 27 | `[0.66495539, 0.04656628, 0.11677747, 0.79371778]` | `-19.989497927` | Initial input | NA |
| 28 | `[0.57776561, 0.42877174, 0.42582587, 0.24900741]` | `-4.025542282` | Initial best observed input/output | Best among initial observations |
| 29 | `[0.73861301, 0.48210263, 0.70936644, 0.50397001]` | `-13.122782332` | Initial input | NA |
| 30 | `[0.85481080, 0.49396462, 0.73530997, 0.80809201]` | `-23.139428398` | Initial input | NA |


### Function 5  

**Description**
> You’re tasked with optimising a four-variable black-box function that represents the yield of a chemical process in a factory. The function is typically unimodal, with a single peak where yield is maximised. Your goal is to find the optimal combination of chemical inputs that delivers the highest possible yield, using systematic exploration and optimisation methods.

> 4 input dimensions; 20 original observations

> Optimization Goal: Maximization



| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.19144708, 0.03819337, 0.60741781, 0.41458414]` | `64.443439863` | Initial input | NA |
| 2 | `[0.75865295, 0.53651774, 0.65600038, 0.36034155]` | `18.301379599` | Initial input | NA |
| 3 | `[0.43834987, 0.80433970, 0.21024527, 0.15129482]` | `0.112939795` | Initial input | NA |
| 4 | `[0.70605083, 0.53419196, 0.26424335, 0.48208755]` | `4.210898129` | Initial input | NA |
| 5 | `[0.83647799, 0.19360965, 0.66389270, 0.78564888]` | `258.370525446` | Initial input | NA |
| 6 | `[0.68343225, 0.11866264, 0.82904591, 0.56757661]` | `78.434388888` | Initial input | NA |
| 7 | `[0.55362148, 0.66734998, 0.32380582, 0.81486975]` | `57.571536933` | Initial input | NA |
| 8 | `[0.35235627, 0.32224153, 0.11697937, 0.47311252]` | `109.571875561` | Initial input | NA |
| 9 | `[0.15378571, 0.72938169, 0.42259844, 0.44307417]` | `8.847991759` | Initial input | NA |
| 10 | `[0.46344227, 0.63002451, 0.10790646, 0.95764390]` | `233.223610171` | Initial input | NA |
| 11 | `[0.67749115, 0.35850951, 0.47959222, 0.07288048]` | `24.423088314` | Initial input | NA |
| 12 | `[0.58397341, 0.14724265, 0.34809746, 0.42861465]` | `64.42014682` | Initial input | NA |
| 13 | `[0.30688872, 0.31687813, 0.62263448, 0.09539906]` | `63.476715785` | Initial input | NA |
| 14 | `[0.51114177, 0.81795700, 0.72871042, 0.11235362]` | `79.729129927` | Initial input | NA |
| 15 | `[0.43893338, 0.77409176, 0.37816709, 0.93369621]` | `355.806817756` | Initial input | NA |
| 16 | `[0.22418902, 0.84648049, 0.87948418, 0.87851568]` | `1088.859618196` | Initial best observed input/output | Best among initial observations |
| 17 | `[0.72526172, 0.47987049, 0.08894684, 0.75976022]` | `28.866751637` | Initial input | NA |
| 18 | `[0.35548161, 0.63961937, 0.41761768, 0.12260384]` | `45.181570347` | Initial input | NA |
| 19 | `[0.11987923, 0.86254031, 0.64333133, 0.84980383]` | `431.612756759` | Initial input | NA |
| 20 | `[0.12688467, 0.15342962, 0.77016219, 0.19051811]` | `9.972331895` | Initial input | NA |


### Function 6 

**Description:**
> You’re optimising a cake recipe using a black-box function with five ingredient inputs, for example flour, sugar, eggs, butter and milk. Each recipe is evaluated with a combined score based on flavour, consistency, calories, waste and cost, where each factor contributes negative points as judged by an expert taster. This means the total score is negative by design. To frame this as a maximisation problem, your goal is to bring that score as close to zero as possible or, equivalently, to maximise the negative of the total sum.

> 5 input dimensions; 20 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.72818610, 0.15469257, 0.73255167, 0.69399651, 0.05640131]` | `-0.714264948` | Initial best observed input/output | Best among initial observations |
| 2 | `[0.24238435, 0.84409997, 0.57780910, 0.67902128, 0.50195289]` | `-1.209955245` | Initial input | NA |
| 3 | `[0.72952261, 0.74810620, 0.67977464, 0.35655228, 0.67105368]` | `-1.67219994` | Initial input | NA |
| 4 | `[0.77062024, 0.11440374, 0.04677993, 0.64832428, 0.27354905]` | `-1.536057709` | Initial input | NA |
| 5 | `[0.61881230, 0.33180214, 0.18728787, 0.75623847, 0.32883480]` | `-0.829236552` | Initial input | NA |
| 6 | `[0.78495809, 0.91068235, 0.70812010, 0.95922543, 0.00491150]` | `-1.247048927` | Initial input | NA |
| 7 | `[0.14511079, 0.89668460, 0.89632223, 0.72627154, 0.23627199]` | `-1.233786381` | Initial input | NA |
| 8 | `[0.94506907, 0.28845905, 0.97880576, 0.96165559, 0.59801594]` | `-1.694343442` | Initial input | NA |
| 9 | `[0.12572016, 0.86272469, 0.02854433, 0.24660527, 0.75120624]` | `-2.571169632` | Initial input | NA |
| 10 | `[0.75759436, 0.35583141, 0.01652290, 0.43420720, 0.11243304]` | `-1.309116353` | Initial input | NA |
| 11 | `[0.53679690, 0.30878091, 0.41187929, 0.38822518, 0.52252830]` | `-1.144784851` | Initial input | NA |
| 12 | `[0.95773967, 0.23566857, 0.09914585, 0.15680593, 0.07131737]` | `-1.912677143` | Initial input | NA |
| 13 | `[0.62930790, 0.80348368, 0.81140844, 0.04561319, 0.11062446]` | `-1.622838952` | Initial input | NA |
| 14 | `[0.02173531, 0.42808424, 0.83593944, 0.48948866, 0.51108173]` | `-1.356682109` | Initial input | NA |
| 15 | `[0.43934426, 0.69892383, 0.42682022, 0.10947609, 0.87788847]` | `-2.018425399` | Initial input | NA |
| 16 | `[0.25890557, 0.79367771, 0.64211390, 0.19667346, 0.59310318]` | `-1.702557841` | Initial input | NA |
| 17 | `[0.43216593, 0.71561781, 0.34181910, 0.70499988, 0.61496184]` | `-1.294246965` | Initial input | NA |
| 18 | `[0.78287982, 0.53633586, 0.44328356, 0.85969983, 0.01032599]` | `-0.935756555` | Initial input | NA |
| 19 | `[0.92177620, 0.93187122, 0.41487637, 0.59505727, 0.73562569]` | `-2.155767764` | Initial input | NA |
| 20 | `[0.12667892, 0.29147030, 0.06452848, 0.68051460, 0.89281919]` | `-1.746882087` | Initial input | NA |


### Function 7 

**Description**
>You’re tasked with optimising an ML model by tuning six hyperparameters, for example learning rate, regularisation strength or number of hidden layers. The function you’re maximising is the model’s performance score (such as accuracy or F1), but since the relationship between inputs and output isn’t known, it’s treated as a black-box function. Because this is a commonly used model, you might benefit from researching best practices or literature to guide your initial search space. Your goal is to find the combination of hyperparameters that yields the highest possible performance.

> 6 input dimensions; 30 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.27262382, 0.32449536, 0.89710881, 0.83295115, 0.15406269, 0.79586362]` | `0.604432696` | Initial input | NA |
| 2 | `[0.54300258, 0.92469390, 0.34156746, 0.64648585, 0.71844033, 0.34313266]` | `0.562753067` | Initial input | NA |
| 3 | `[0.09083225, 0.66152938, 0.06593091, 0.25857701, 0.96345285, 0.64026540]` | `0.007503237` | Initial input | NA |
| 4 | `[0.11886697, 0.61505494, 0.90581639, 0.85530030, 0.41363143, 0.58523563]` | `0.061424303` | Initial input | NA |
| 5 | `[0.63021764, 0.83809690, 0.68001305, 0.73189509, 0.52673671, 0.34842921]` | `0.273046801` | Initial input | NA |
| 6 | `[0.76491917, 0.25588292, 0.60908422, 0.21807904, 0.32294277, 0.09579366]` | `0.083746572` | Initial input | NA |
| 7 | `[0.05789554, 0.49167222, 0.24742222, 0.21811844, 0.42042833, 0.73096984]` | `1.364968304` | Initial best observed input/output | Best among initial observations |
| 8 | `[0.19525188, 0.07922665, 0.55458046, 0.17056682, 0.01494418, 0.10703171]` | `0.092644955` | Initial input | NA |
| 9 | `[0.64230298, 0.83687455, 0.02179269, 0.10148801, 0.68307083, 0.69241640]` | `0.017869599` | Initial input | NA |
| 10 | `[0.78994255, 0.19554501, 0.57562333, 0.07365919, 0.25904917, 0.05109986]` | `0.033564936` | Initial input | NA |
| 11 | `[0.52849733, 0.45742436, 0.36009569, 0.36204551, 0.81689098, 0.63747637]` | `0.073516304` | Initial input | NA |
| 12 | `[0.72261522, 0.01181284, 0.06364591, 0.16517311, 0.07924415, 0.35995166]` | `0.206309698` | Initial input | NA |
| 13 | `[0.07566492, 0.33450212, 0.13273274, 0.60831236, 0.91838592, 0.82233079]` | `0.008825634` | Initial input | NA |
| 14 | `[0.94245084, 0.37743962, 0.48612233, 0.22879108, 0.08263175, 0.71195755]` | `0.268400317` | Initial input | NA |
| 15 | `[0.14864702, 0.03394336, 0.72880565, 0.31606646, 0.02176938, 0.51691776]` | `0.611525528` | Initial input | NA |
| 16 | `[0.81711239, 0.54816823, 0.10334758, 0.12436955, 0.72823482, 0.44967361]` | `0.014798183` | Initial input | NA |
| 17 | `[0.41762629, 0.06409998, 0.24566877, 0.55904080, 0.19153138, 0.25464092]` | `0.274892508` | Initial input | NA |
| 18 | `[0.72628566, 0.46489581, 0.92457051, 0.80724540, 0.63543840, 0.14341787]` | `0.066763247` | Initial input | NA |
| 19 | `[0.31981043, 0.52009759, 0.29067775, 0.87670668, 0.49503469, 0.61908250]` | `0.042118355` | Initial input | NA |
| 20 | `[0.87987128, 0.39796199, 0.00363456, 0.95699064, 0.26451373, 0.11486924]` | `0.002701465` | Initial input | NA |
| 21 | `[0.54124078, 0.63140314, 0.03190205, 0.44998156, 0.79865282, 0.63370429]` | `0.018209073` | Initial input | NA |
| 22 | `[0.22634792, 0.11502581, 0.82474966, 0.94538372, 0.90531153, 0.95101392]` | `0.007016028` | Initial input | NA |
| 23 | `[0.68685257, 0.04101721, 0.00757301, 0.28500900, 0.69156848, 0.65554290]` | `0.100506611` | Initial input | NA |
| 24 | `[0.17597754, 0.62441650, 0.29554198, 0.46955276, 0.09776977, 0.72814108]` | `0.475395516` | Initial input | NA |
| 25 | `[0.88164674, 0.20445019, 0.41447436, 0.42038468, 0.26491501, 0.73066019]` | `0.675141631` | Initial input | NA |
| 26 | `[0.06661051, 0.52804507, 0.81609520, 0.96101714, 0.08650933, 0.77778822]` | `0.516457219` | Initial input | NA |
| 27 | `[0.93246638, 0.48881189, 0.25860774, 0.95624344, 0.19042781, 0.51985176]` | `0.00377748` | Initial input | NA |
| 28 | `[0.84686697, 0.14242917, 0.06066859, 0.75629213, 0.55239830, 0.08130609]` | `0.003134333` | Initial input | NA |
| 29 | `[0.80628208, 0.32412237, 0.72607601, 0.14871213, 0.71937640, 0.36288398]` | `0.021342523` | Initial input | NA |
| 30 | `[0.47682313, 0.34094195, 0.01433523, 0.88013956, 0.99865470, 0.07966402]` | `0.095411159` | Initial input | NA |

### Function 8 
**Description**

> You’re optimising an eight-dimensional black-box function, where each of the eight input parameters affects the output, but the internal mechanics are unknown. Your objective is to find the parameter combination that maximises the function’s output, such as performance, efficiency or validation accuracy. Because the function is high-dimensional and likely complex, global optimisation is hard, so identifying strong local maxima is often a practical strategy.For example, imagine you’re tuning an ML model with eight hyperparameters: learning rate, batch size, number of layers, dropout rate, regularisation strength, activation function (numerically encoded), optimiser type (encoded) and initial weight range. Each input set returns a single validation accuracy score between 0 and 1. Your goal is to maximise this score.

> 8 input dimensions; 40 original observations

> Optimization Goal: Maximization

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.60499445, 0.29221502, 0.90845275, 0.35550624, 0.20166872, 0.57533801, 0.31031095, 0.73428138]` | `7.398721101` | Initial input | NA |
| 2 | `[0.17800696, 0.56622265, 0.99486184, 0.21032501, 0.32015266, 0.70790879, 0.63538449, 0.10713163]` | `7.005227362` | Initial input | NA |
| 3 | `[0.00907698, 0.81162615, 0.52052036, 0.07568668, 0.26511183, 0.09165169, 0.59241515, 0.36732026]` | `8.459481616` | Initial input | NA |
| 4 | `[0.50602816, 0.65373012, 0.36341078, 0.17798105, 0.09372830, 0.19742533, 0.75582690, 0.29247234]` | `8.284007811` | Initial input | NA |
| 5 | `[0.35990926, 0.24907568, 0.49599717, 0.70921498, 0.11498719, 0.28920692, 0.55729515, 0.59388173]` | `8.606116791` | Initial input | NA |
| 6 | `[0.77881834, 0.00341950, 0.33798313, 0.51952778, 0.82090699, 0.53724669, 0.55134710, 0.66003209]` | `8.541747924` | Initial input | NA |
| 7 | `[0.90864932, 0.06224970, 0.23825955, 0.76660355, 0.13233596, 0.99024381, 0.68806782, 0.74249594]` | `7.327434576` | Initial input | NA |
| 8 | `[0.58637144, 0.88073573, 0.74502075, 0.54603485, 0.00964888, 0.74899176, 0.23090707, 0.09791562]` | `7.299872047` | Initial input | NA |
| 9 | `[0.76113733, 0.85467239, 0.38212433, 0.33735198, 0.68970832, 0.30985305, 0.63137968, 0.04195607]` | `7.957874742` | Initial input | NA |
| 10 | `[0.98493320, 0.69950626, 0.99888550, 0.18014846, 0.58014315, 0.23108719, 0.49082694, 0.31368272]` | `5.59219339` | Initial input | NA |
| 11 | `[0.11207131, 0.43773566, 0.59659878, 0.59277563, 0.22698177, 0.41010452, 0.92123758, 0.67475276]` | `7.854540991` | Initial input | NA |
| 12 | `[0.79188751, 0.57619134, 0.69452836, 0.28342378, 0.13675546, 0.27916186, 0.84276726, 0.62532792]` | `6.791985783` | Initial input | NA |
| 13 | `[0.14355030, 0.93741452, 0.23232482, 0.00904349, 0.41457893, 0.40932517, 0.55377852, 0.20584080]` | `8.976554022` | Initial input | NA |
| 14 | `[0.76991655, 0.45875909, 0.55900044, 0.69460444, 0.50319902, 0.72834638, 0.78425353, 0.66313109]` | `7.379082904` | Initial input | NA |
| 15 | `[0.05644741, 0.06595555, 0.02292868, 0.03878647, 0.40393544, 0.80105533, 0.48830701, 0.89308498]` | `9.598482003` | Initial best observed input/output | Best among initial observations |
| 16 | `[0.86243745, 0.48273382, 0.28186940, 0.54410223, 0.88749026, 0.38265469, 0.60190199, 0.47646169]` | `8.159983192` | Initial input | NA |
| 17 | `[0.35151190, 0.59006494, 0.90943630, 0.67840835, 0.21282566, 0.08846038, 0.41015300, 0.19572429]` | `7.131623966` | Initial input | NA |
| 18 | `[0.73590364, 0.03461189, 0.72803027, 0.14742652, 0.29574314, 0.44511731, 0.97517969, 0.37433978]` | `6.767962535` | Initial input | NA |
| 19 | `[0.68029397, 0.25510465, 0.86218799, 0.13439582, 0.32632920, 0.28790687, 0.43501048, 0.36420013]` | `7.433744072` | Initial input | NA |
| 20 | `[0.04432925, 0.01358149, 0.25819824, 0.57764416, 0.05127992, 0.15856307, 0.59103012, 0.07795293]` | `9.013075146` | Initial input | NA |
| 21 | `[0.77834548, 0.75114565, 0.31414221, 0.90298577, 0.33538166, 0.38632267, 0.74897249, 0.98875510]` | `7.310893815` | Initial input | NA |
| 22 | `[0.89888711, 0.52364170, 0.87678325, 0.21869645, 0.90026089, 0.28276624, 0.91107791, 0.47239822]` | `5.841067313` | Initial input | NA |
| 23 | `[0.14512029, 0.11932754, 0.42088822, 0.38760861, 0.15542283, 0.87517163, 0.51055967, 0.72861058]` | `9.141639493` | Initial input | NA |
| 24 | `[0.33895442, 0.56693202, 0.37675110, 0.09891573, 0.65945169, 0.24554809, 0.76248278, 0.73215347]` | `8.817558441` | Initial input | NA |
| 25 | `[0.17615002, 0.29396143, 0.97567997, 0.79393631, 0.92340076, 0.03084229, 0.80325452, 0.59589758]` | `6.451943125` | Initial input | NA |
| 26 | `[0.02894663, 0.02827906, 0.48137155, 0.61317460, 0.67266045, 0.02211341, 0.60148330, 0.52488505]` | `8.830745046` | Initial input | NA |
| 27 | `[0.19263987, 0.63067728, 0.41679584, 0.49052929, 0.79608602, 0.65456706, 0.27624119, 0.29551759]` | `9.344274281` | Initial input | NA |
| 28 | `[0.94318502, 0.21885062, 0.72118408, 0.42459707, 0.98690200, 0.53518298, 0.71474318, 0.96009372]` | `6.887846394` | Initial input | NA |
| 29 | `[0.53272140, 0.83369260, 0.07139900, 0.11681148, 0.73069311, 0.93737559, 0.86650798, 0.12790200]` | `8.042212542` | Initial input | NA |
| 30 | `[0.44709584, 0.84395253, 0.72954612, 0.63915138, 0.40928714, 0.13264569, 0.03590888, 0.44683847]` | `7.692368046` | Initial input | NA |
| 31 | `[0.38222497, 0.55713584, 0.85310163, 0.33379569, 0.26572127, 0.48087292, 0.23764706, 0.76863196]` | `7.923758772` | Initial input | NA |
| 32 | `[0.53281953, 0.86230848, 0.53826712, 0.04944293, 0.71970119, 0.90670590, 0.10823094, 0.52534791]` | `8.421759238` | Initial input | NA |
| 33 | `[0.39486519, 0.33180167, 0.74075430, 0.69786172, 0.73740444, 0.78377681, 0.25449546, 0.87114551]` | `8.2780624` | Initial input | NA |
| 34 | `[0.98594539, 0.87305363, 0.07039262, 0.05358729, 0.73415296, 0.52025852, 0.81104004, 0.10336036]` | `7.113457164` | Initial input | NA |
| 35 | `[0.96457339, 0.97397979, 0.66375335, 0.66221599, 0.67312167, 0.90523762, 0.45887462, 0.56091750]` | `6.402588415` | Initial input | NA |
| 36 | `[0.47207071, 0.16820264, 0.08642757, 0.45265551, 0.48061922, 0.62243949, 0.92897446, 0.11253627]` | `8.472936317` | Initial input | NA |
| 37 | `[0.85600695, 0.63889370, 0.32619202, 0.66850311, 0.24029837, 0.21029889, 0.16754636, 0.96358986]` | `7.977684585` | Initial input | NA |
| 38 | `[0.81003174, 0.63504604, 0.26954758, 0.86960534, 0.66192159, 0.25225873, 0.76567003, 0.89054867]` | `7.460872195` | Initial input | NA |
| 39 | `[0.79625252, 0.00703653, 0.35569738, 0.48756605, 0.74051962, 0.70665010, 0.99291449, 0.38173437]` | `7.436593527` | Initial input | NA |
| 40 | `[0.48124533, 0.10246072, 0.21948594, 0.67732237, 0.24750919, 0.24434086, 0.16382453, 0.71596164]` | `9.183005245` | Initial input | NA |


