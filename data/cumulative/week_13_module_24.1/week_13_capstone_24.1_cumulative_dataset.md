## **Capstone 24.1 — Week 13 Cumulative Dataset (including original observations and Weeks 1–13)**

### **Purpose:** Preserve all original observations and append submitted inputs and actual outputs through Week 13 chronologically for cumulative comparison.

#### **How to read the data?**

> All eight functions are maximisation problems: a higher output is better, even when values are negative. “Best observed” does not mean the global optimum is known.

> Each function table preserves every original observation in its original row order and appends weekly submissions chronologically. The initial best is marked in its existing row; it is not moved or duplicated. The `Input type` and `Observations` columns make each record traceable.



### **Function 1 — 2 input dimensions; 10 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|--------------:|---:|------:|-----------:|
| 1 | `[0.31940389, 0.76295937]` | `1.322677040e-79` | Initial input | - |
| 2 | `[0.57432921, 0.87989810]` | `1.033078238e-46` | Initial input | - |
| 3 | `[0.73102363, 0.73299988]` | `7.710875115e-16` | Initial best observed input/output | Best among initial observations |
| 4 | `[0.84035342, 0.26473161]` | `3.341771008e-124` | Initial input | - |
| 5 | `[0.65011406, 0.68152635]` | `-0.003606063` | Initial input | - |
| 6 | `[0.41043714, 0.14755430]` | `-2.159249036e-54` | Initial input | - |
| 7 | `[0.31269116, 0.07872278]` | `-2.089093270e-91` | Initial input | - |
| 8 | `[0.68341817, 0.86105746]` | `2.535001154e-40` | Initial input | - |
| 9 | `[0.08250725, 0.40348751]` | `3.606771190e-81` | Initial input | - |
| 10 | `[0.88388983, 0.58225397]` | `6.229856468e-48` | Initial input | - |
| 11 | `[0.73102400, 0.73300000]` | `7.709397205e-16` | Week 1 — Module 12.1 submission | Approximately unchanged; slightly lower |
| 12 | `[0.73150000, 0.73250000]` | `7.831503688340229e-16` | Week 2 — Module 13.1 submission | New best observed output; higher than previous best |
| 13 | `[0.73120000, 0.73320000]` | `6.645996433858816e-16` | Week 3 — Module 14.1 submission | No improvement; lower than the Week 2 best |
| 14 | `[0.73135000, 0.73275000]` | `7.513867685425327e-16` | Week 4 — Module 15.1 submission | No improvement; lower than the previous best |
| 15 | `[0.49678300, 0.64669800]` | `4.041191330288987e-13` | Week 5 — Module 16.1 submission | New best observed output; higher than previous best |
| 16 | `[0.49135300, 0.62686400]` | `1.1626016641555951e-13` | Week 6 — Module 17.1 submission | No improvement; lower than previous best |
| 17 | `[0.48612200, 0.64488500]` | `6.9457066084231195e-15` | Week 7 — Module 18.1 submission | No improvement; lower than previous best |
| 18 | `[0.49750000, 0.64550000]` | `5.803315472230092e-13` | Week 8 — Module 19.1 submission | New best observed output; higher than previous best |
| 19 | `[0.49820000, 0.64620000]` | `6.956728776334654e-13` | Week 9 — Module 20.1 submission | New best observed output; higher than previous best |
| 20 | `[0.49860000, 0.64660000]` | `7.6889291971285e-13` | Week 10 — Module 21.1 submission | New best observed output; higher than previous best |
| 21 | `[0.63129200, 0.87055000]` | `-3.8099768844226043e-41` | Week 11 — Module 22.1 submission | No improvement; lower than previous best |
| 22 | `[0.438868, 0.218854]` | `-3.501502e-30` | Week 12 — Module 23.1 submission (Thompson Sampling) | No improvement; below the previous best-observed output |
| 23 | `[0.787568, 0.754775]` | `1.4888416114551438e-29` | Week 13 — Module 24.1 submission (PI) | No improvement; below Week 10 best observed output |

### **Function 2 — 2 input dimensions; 10 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.66579958, 0.12396913]` | `0.538996119` | Initial input | - |
| 2 | `[0.87779099, 0.77862750]` | `0.42058624` | Initial input | - |
| 3 | `[0.14269907, 0.34900513]` | `-0.065623624` | Initial input | - |
| 4 | `[0.84527543, 0.71112027]` | `0.293992912` | Initial input | - |
| 5 | `[0.45464714, 0.29045518]` | `0.21496451` | Initial input | - |
| 6 | `[0.57771284, 0.77197318]` | `0.02310555` | Initial input | - |
| 7 | `[0.43816606, 0.68501826]` | `0.244619344` | Initial input | - |
| 8 | `[0.34174959, 0.02869772]` | `0.038749015` | Initial input | - |
| 9 | `[0.33864816, 0.21386725]` | `-0.013857618` | Initial input | - |
| 10 | `[0.70263656, 0.92656420]` | `0.611205216` | Initial best observed input/output | Best among initial observations |
| 11 | `[0.75000000, 0.90000000]` | `0.285861592` | Week 1 — Module 12.1 submission | No improvement; lower than initial best |
| 12 | `[0.70200000, 0.92700000]` | `0.6898318809204292` | Week 2 — Module 13.1 submission | New best observed output; higher than previous best |
| 13 | `[0.70500000, 0.92500000]` | `0.5049697900139412` | Week 3 — Module 14.1 submission | No improvement; lower than the Week 2 best |
| 14 | `[0.69548400, 0.93344900]` | `0.5961208295769431` | Week 4 — Module 15.1 submission | No improvement; lower than the previous best |
| 15 | `[0.69249300, 0.92130200]` | `0.6499212492519839` | Week 5 — Module 16.1 submission | No improvement; lower than previous best |
| 16 | `[0.69776500, 0.92927300]` | `0.5816397734360063` | Week 6 — Module 17.1 submission | No improvement; lower than previous best |
| 17 | `[0.70474100, 0.93878600]` | `0.5464105429090778` | Week 7 — Module 18.1 submission | No improvement; lower than previous best |
| 18 | `[0.69950000, 0.93050000]` | `0.6011504336952722` | Week 8 — Module 19.1 submission | No improvement; lower than previous best |
| 19 | `[0.70280000, 0.92740000]` | `0.6115327417692014` | Week 9 — Module 20.1 submission | No improvement; lower than previous best |
| 20 | `[0.70150000, 0.92600000]` | `0.5972726399569299` | Week 10 — Module 21.1 submission | No improvement; lower than previous best |
| 21 | `[0.68440100, 0.91705300]` | `0.6193588596082606` | Week 11 — Module 22.1 submission | No improvement; lower than previous best |
| 22 | `[0.700196, 0.950840]` | `0.526653302` | Week 12 — Module 23.1 submission (LogEI) | No improvement; below the previous best-observed output |
| 23 | `[0.719388, 0.913228]` | `0.5950223875108493` | Week 13 — Module 24.1 submission (UCB) | No improvement; below Week 2 best observed output |

### **Function 3 — 3 input dimensions; 15 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.17152521, 0.34391687, 0.24873720]` | `-0.1121222` | Initial input | - |
| 2 | `[0.24211446, 0.64407427, 0.27243281]` | `-0.08796286` | Initial input | - |
| 3 | `[0.53490572, 0.39850092, 0.17338873]` | `-0.111414654` | Initial input | - |
| 4 | `[0.49258141, 0.61159319, 0.34017639]` | `-0.034835313` | Initial best observed input/output | Best among initial observations |
| 5 | `[0.13462167, 0.21991724, 0.45820622]` | `-0.048007584` | Initial input | - |
| 6 | `[0.34552327, 0.94135983, 0.26936348]` | `-0.110620913` | Initial input | - |
| 7 | `[0.15183663, 0.43999062, 0.99088187]` | `-0.398925513` | Initial input | - |
| 8 | `[0.64550284, 0.39714294, 0.91977134]` | `-0.113868515` | Initial input | - |
| 9 | `[0.74691195, 0.28419631, 0.22629985]` | `-0.131460609` | Initial input | - |
| 10 | `[0.17047699, 0.69703240, 0.14916943]` | `-0.094189561` | Initial input | - |
| 11 | `[0.22054934, 0.29782524, 0.34355534]` | `-0.046947406` | Initial input | - |
| 12 | `[0.66601366, 0.67198515, 0.24629530]` | `-0.105965036` | Initial input | - |
| 13 | `[0.04680895, 0.23136024, 0.77061759]` | `-0.118048256` | Initial input | - |
| 14 | `[0.60009728, 0.72513573, 0.06608864]` | `-0.036377828` | Initial input | - |
| 15 | `[0.96599485, 0.86111969, 0.56682913]` | `-0.056758372` | Initial input | - |
| 16 | `[0.50000000, 0.60000000, 0.35000000]` | `-0.027375645` | Week 1 — Module 12.1 submission | New best observed output; higher than initial best |
| 17 | `[0.49300000, 0.61200000, 0.34000000]` | `-0.04203023683299714` | Week 2 — Module 13.1 submission | No improvement; lower than previous best |
| 18 | `[0.50000000, 0.60500000, 0.34500000]` | `-0.030219649713843423` | Week 3 — Module 14.1 submission | No improvement; lower than the Week 1 best |
| 19 | `[0.48775400, 0.60159600, 0.04410700]` | `-0.04984046491433152` | Week 4 — Module 15.1 submission | No improvement; lower than the previous best |
| 20 | `[0.49250700, 0.58789600, 0.98670300]` | `-0.39820064255788024` | Week 5 — Module 16.1 submission | No improvement; lower than previous best |
| 21 | `[0.48345200, 0.60749800, 0.33226600]` | `-0.05039186626748979` | Week 6 — Module 17.1 submission | No improvement; lower than previous best |
| 22 | `[0.48881700, 0.60781900, 0.37868300]` | `-0.013898556666118583` | Week 7 — Module 18.1 submission | New best observed output; higher than previous best |
| 23 | `[0.49000000, 0.60900000, 0.37600000]` | `-0.02130365500639359` | Week 8 — Module 19.1 submission | No improvement; lower than previous best |
| 24 | `[0.48950000, 0.60850000, 0.37750000]` | `-0.022008779393223096` | Week 9 — Module 20.1 submission | No improvement; lower than previous best |
| 25 | `[0.48910000, 0.60820000, 0.37820000]` | `-0.03071458290599969` | Week 10 — Module 21.1 submission | No improvement; lower than previous best |
| 26 | `[0.49379500, 0.58811800, 0.38030100]` | `-0.029667181637644265` | Week 11 — Module 22.1 submission | No improvement; lower than previous best |
| 27 | `[0.968228, 0.315841, 0.306593]` | `-0.075413455` | Week 12 — Module 23.1 submission (Thompson Sampling) | No improvement; below the previous best-observed output |
| 28 | `[0.470300, 0.601478, 0.393461]` | `-0.008857110391011853` | Week 13 — Module 24.1 submission (UCB) | New cumulative best observed output; higher than previous best |

### **Function 4 — 4 input dimensions; 30 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.89698105, 0.72562797, 0.17540431, 0.70169437]` | `-22.108287785` | Initial input | - |
| 2 | `[0.88935640, 0.49958786, 0.53926886, 0.50878344]` | `-14.601396632` | Initial input | - |
| 3 | `[0.25094624, 0.03369313, 0.14538002, 0.49493242]` | `-11.699932464` | Initial input | - |
| 4 | `[0.34696206, 0.00625040, 0.76056361, 0.61302356]` | `-16.053765111` | Initial input | - |
| 5 | `[0.12487118, 0.12977019, 0.38440048, 0.28707610]` | `-10.069633426` | Initial input | - |
| 6 | `[0.80130271, 0.50023109, 0.70664456, 0.19510284]` | `-15.487082538` | Initial input | - |
| 7 | `[0.24770826, 0.06044543, 0.04218635, 0.44132425]` | `-12.681684977` | Initial input | - |
| 8 | `[0.74670224, 0.75709150, 0.36935306, 0.20656628]` | `-16.026399769` | Initial input | - |
| 9 | `[0.40066503, 0.07257425, 0.88676825, 0.24384229]` | `-17.049234648` | Initial input | - |
| 10 | `[0.62607060, 0.58675126, 0.43880578, 0.77885769]` | `-12.741765988` | Initial input | - |
| 11 | `[0.95713529, 0.59764438, 0.76611385, 0.77620991]` | `-27.316396356` | Initial input | - |
| 12 | `[0.73281243, 0.14524998, 0.47681272, 0.13336573]` | `-13.527648872` | Initial input | - |
| 13 | `[0.65511548, 0.07239183, 0.68715175, 0.08151656]` | `-16.679115197` | Initial input | - |
| 14 | `[0.21973443, 0.83203134, 0.48286416, 0.08256923]` | `-16.507158564` | Initial input | - |
| 15 | `[0.48859419, 0.21196510, 0.93917791, 0.37619173]` | `-17.817999339` | Initial input | - |
| 16 | `[0.16713049, 0.87655456, 0.21723954, 0.95980098]` | `-26.56182083` | Initial input | - |
| 17 | `[0.21691119, 0.16608583, 0.24137226, 0.77006248]` | `-12.758324217` | Initial input | - |
| 18 | `[0.38748784, 0.80453226, 0.75179548, 0.72382744]` | `-19.441557624` | Initial input | - |
| 19 | `[0.98562189, 0.66693268, 0.15678328, 0.85653480]` | `-28.903273674` | Initial input | - |
| 20 | `[0.03782483, 0.66485335, 0.16198218, 0.25392378]` | `-13.702746938` | Initial input | - |
| 21 | `[0.68348638, 0.90277010, 0.33541983, 0.99948256]` | `-29.427091402` | Initial input | - |
| 22 | `[0.17034731, 0.75695908, 0.27652049, 0.53123150]` | `-11.56574199` | Initial input | - |
| 23 | `[0.85965692, 0.91959232, 0.20613873, 0.09779683]` | `-26.857786438` | Initial input | - |
| 24 | `[0.28213837, 0.50598691, 0.53053084, 0.09630162]` | `-7.966775351` | Initial input | - |
| 25 | `[0.32607578, 0.47236690, 0.45319200, 0.10588734]` | `-6.702089255` | Initial input | - |
| 26 | `[0.94838936, 0.89451301, 0.85163782, 0.55219629]` | `-32.625660216` | Initial input | - |
| 27 | `[0.66495539, 0.04656628, 0.11677747, 0.79371778]` | `-19.989497927` | Initial input | - |
| 28 | `[0.57776561, 0.42877174, 0.42582587, 0.24900741]` | `-4.025542282` | Initial best observed input/output | Best among initial observations |
| 29 | `[0.73861301, 0.48210263, 0.70936644, 0.50397001]` | `-13.122782332` | Initial input | - |
| 30 | `[0.85481080, 0.49396462, 0.73530997, 0.80809201]` | `-23.139428398` | Initial input | - |
| 31 | `[0.58000000, 0.43000000, 0.42000000, 0.25000000]` | `-4.063231731` | Week 1 — Module 12.1 submission | No improvement; lower than initial best |
| 32 | `[0.57800000, 0.42900000, 0.42600000, 0.24900000]` | `-4.029703746081889` | Week 2 — Module 13.1 submission | No improvement; lower than previous best |
| 33 | `[0.57700000, 0.43000000, 0.42500000, 0.25000000]` | `-3.996827359512991` | Week 3 — Module 14.1 submission | New best observed output; higher than the previous best |
| 34 | `[0.44433900, 0.44663800, 0.40936200, 0.39140400]` | `-0.15082358590214495` | Week 4 — Module 15.1 submission | New best observed output; higher than previous best |
| 35 | `[0.38039400, 0.38452800, 0.42237300, 0.42368700]` | `0.5015103143906221` | Week 5 — Module 16.1 submission | New best observed output; higher than previous best |
| 36 | `[0.38426400, 0.37773500, 0.36275700, 0.47034700]` | `-1.0703836216030136` | Week 6 — Module 17.1 submission | No improvement; lower than previous best |
| 37 | `[0.31984000, 0.39229200, 0.50345000, 0.44849600]` | `-1.9074904006450626` | Week 7 — Module 18.1 submission | No improvement; lower than previous best |
| 38 | `[0.36500000, 0.40000000, 0.44000000, 0.41000000]` | `0.3541934403247926` | Week 8 — Module 19.1 submission | No improvement; lower than previous best |
| 39 | `[0.38120000, 0.38530000, 0.42150000, 0.42450000]` | `0.4918725441689067` | Week 9 — Module 20.1 submission | No improvement; lower than previous best |
| 40 | `[0.38080000, 0.38490000, 0.42280000, 0.42410000]` | `0.49468938206876745` | Week 10 — Module 21.1 submission | No improvement; higher than Week 9 but below previous best |
| 41 | `[0.40780800, 0.35396000, 0.40748400, 0.34710600]` | `0.6017912810818484` | Week 11 — Module 22.1 submission | New best observed output; higher than previous best |
| 42 | `[0.351294, 0.385732, 0.405655, 0.371842]` | `0.460261803` | Week 12 — Module 23.1 submission (LogEI) | No improvement; below the previous best-observed output |
| 43 | `[0.458108, 0.343782, 0.432584, 0.393151]` | `-0.26542374670932345` | Week 13 — Module 24.1 submission (EI) | No improvement; below Week 11 best observed output |

### **Function 5 — 4 input dimensions; 20 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.19144708, 0.03819337, 0.60741781, 0.41458414]` | `64.443439863` | Initial input | - |
| 2 | `[0.75865295, 0.53651774, 0.65600038, 0.36034155]` | `18.301379599` | Initial input | - |
| 3 | `[0.43834987, 0.80433970, 0.21024527, 0.15129482]` | `0.112939795` | Initial input | - |
| 4 | `[0.70605083, 0.53419196, 0.26424335, 0.48208755]` | `4.210898129` | Initial input | - |
| 5 | `[0.83647799, 0.19360965, 0.66389270, 0.78564888]` | `258.370525446` | Initial input | - |
| 6 | `[0.68343225, 0.11866264, 0.82904591, 0.56757661]` | `78.434388888` | Initial input | - |
| 7 | `[0.55362148, 0.66734998, 0.32380582, 0.81486975]` | `57.571536933` | Initial input | - |
| 8 | `[0.35235627, 0.32224153, 0.11697937, 0.47311252]` | `109.571875561` | Initial input | - |
| 9 | `[0.15378571, 0.72938169, 0.42259844, 0.44307417]` | `8.847991759` | Initial input | - |
| 10 | `[0.46344227, 0.63002451, 0.10790646, 0.95764390]` | `233.223610171` | Initial input | - |
| 11 | `[0.67749115, 0.35850951, 0.47959222, 0.07288048]` | `24.423088314` | Initial input | - |
| 12 | `[0.58397341, 0.14724265, 0.34809746, 0.42861465]` | `64.42014682` | Initial input | - |
| 13 | `[0.30688872, 0.31687813, 0.62263448, 0.09539906]` | `63.476715785` | Initial input | - |
| 14 | `[0.51114177, 0.81795700, 0.72871042, 0.11235362]` | `79.729129927` | Initial input | - |
| 15 | `[0.43893338, 0.77409176, 0.37816709, 0.93369621]` | `355.806817756` | Initial input | - |
| 16 | `[0.22418902, 0.84648049, 0.87948418, 0.87851568]` | `1088.859618196` | Initial best observed input/output | Best among initial observations |
| 17 | `[0.72526172, 0.47987049, 0.08894684, 0.75976022]` | `28.866751637` | Initial input | - |
| 18 | `[0.35548161, 0.63961937, 0.41761768, 0.12260384]` | `45.181570347` | Initial input | - |
| 19 | `[0.11987923, 0.86254031, 0.64333133, 0.84980383]` | `431.612756759` | Initial input | - |
| 20 | `[0.12688467, 0.15342962, 0.77016219, 0.19051811]` | `9.972331895` | Initial input | - |
| 21 | `[0.25000000, 0.85000000, 0.90000000, 0.90000000]` | `1321.761858822` | Week 1 — Module 12.1 submission | New best observed output |
| 22 | `[0.22400000, 0.84600000, 0.87900000, 0.87900000]` | `1086.8252773616248` | Week 2 — Module 13.1 submission | No improvement; lower than Week 1 best |
| 23 | `[0.24000000, 0.85000000, 0.89000000, 0.88500000]` | `1188.461508503612` | Week 3 — Module 14.1 submission | No improvement; lower than the Week 1 best |
| 24 | `[0.25044400, 0.88670500, 0.99674500, 0.99231200]` | `3099.5731007238273` | Week 4 — Module 15.1 submission | New best observed output; higher than previous best |
| 25 | `[0.09033100, 0.17955400, 0.99927100, 0.97061400]` | `1386.8955477749887` | Week 5 — Module 16.1 submission | No improvement; lower than previous best |
| 26 | `[0.64794900, 0.91319400, 0.99609800, 0.99689300]` | `3943.6050439300657` | Week 6 — Module 17.1 submission | New best observed output; higher than previous best |
| 27 | `[0.99509700, 0.92889000, 0.99061500, 0.90523000]` | `5833.796207374595` | Week 7 — Module 18.1 submission | New best observed output; higher than previous best |
| 28 | `[0.99000000, 0.94000000, 0.98500000, 0.91500000]` | `5931.056863459192` | Week 8 — Module 19.1 submission | New best observed output; higher than previous best |
| 29 | `[0.99200000, 0.94200000, 0.98700000, 0.91700000]` | `6045.060192983037` | Week 9 — Module 20.1 submission | New best observed output; higher than previous best |
| 30 | `[0.99300000, 0.94300000, 0.98800000, 0.91800000]` | `6102.735570024084` | Week 10 — Module 21.1 submission | New best observed output; higher than previous best |
| 31 | `[0.99566400, 0.99506500, 0.99770700, 0.90342000]` | `6917.275350873758` | Week 11 — Module 22.1 submission | New best observed output; higher than previous best |
| 32 | `[0.003407, 0.569104, 0.998849, 0.900036]` | `1157.760224` | Week 12 — Module 23.1 submission (LogEI) | No improvement; below the previous best-observed output |
| 33 | `[0.001737, 0.003153, 0.081281, 0.987866]` | `158.11644236425093` | Week 13 — Module 24.1 submission (EI) | No improvement; below Week 11 best observed output |

### **Function 6 — 5 input dimensions; 20 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.72818610, 0.15469257, 0.73255167, 0.69399651, 0.05640131]` | `-0.714264948` | Initial best observed input/output | Best among initial observations |
| 2 | `[0.24238435, 0.84409997, 0.57780910, 0.67902128, 0.50195289]` | `-1.209955245` | Initial input | - |
| 3 | `[0.72952261, 0.74810620, 0.67977464, 0.35655228, 0.67105368]` | `-1.67219994` | Initial input | - |
| 4 | `[0.77062024, 0.11440374, 0.04677993, 0.64832428, 0.27354905]` | `-1.536057709` | Initial input | - |
| 5 | `[0.61881230, 0.33180214, 0.18728787, 0.75623847, 0.32883480]` | `-0.829236552` | Initial input | - |
| 6 | `[0.78495809, 0.91068235, 0.70812010, 0.95922543, 0.00491150]` | `-1.247048927` | Initial input | - |
| 7 | `[0.14511079, 0.89668460, 0.89632223, 0.72627154, 0.23627199]` | `-1.233786381` | Initial input | - |
| 8 | `[0.94506907, 0.28845905, 0.97880576, 0.96165559, 0.59801594]` | `-1.694343442` | Initial input | - |
| 9 | `[0.12572016, 0.86272469, 0.02854433, 0.24660527, 0.75120624]` | `-2.571169632` | Initial input | - |
| 10 | `[0.75759436, 0.35583141, 0.01652290, 0.43420720, 0.11243304]` | `-1.309116353` | Initial input | - |
| 11 | `[0.53679690, 0.30878091, 0.41187929, 0.38822518, 0.52252830]` | `-1.144784851` | Initial input | - |
| 12 | `[0.95773967, 0.23566857, 0.09914585, 0.15680593, 0.07131737]` | `-1.912677143` | Initial input | - |
| 13 | `[0.62930790, 0.80348368, 0.81140844, 0.04561319, 0.11062446]` | `-1.622838952` | Initial input | - |
| 14 | `[0.02173531, 0.42808424, 0.83593944, 0.48948866, 0.51108173]` | `-1.356682109` | Initial input | - |
| 15 | `[0.43934426, 0.69892383, 0.42682022, 0.10947609, 0.87788847]` | `-2.018425399` | Initial input | - |
| 16 | `[0.25890557, 0.79367771, 0.64211390, 0.19667346, 0.59310318]` | `-1.702557841` | Initial input | - |
| 17 | `[0.43216593, 0.71561781, 0.34181910, 0.70499988, 0.61496184]` | `-1.294246965` | Initial input | - |
| 18 | `[0.78287982, 0.53633586, 0.44328356, 0.85969983, 0.01032599]` | `-0.935756555` | Initial input | - |
| 19 | `[0.92177620, 0.93187122, 0.41487637, 0.59505727, 0.73562569]` | `-2.155767764` | Initial input | - |
| 20 | `[0.12667892, 0.29147030, 0.06452848, 0.68051460, 0.89281919]` | `-1.746882087` | Initial input | - |
| 21 | `[0.70000000, 0.20000000, 0.75000000, 0.70000000, 0.10000000]` | `-0.544254458` | Week 1 — Module 12.1 submission | New best observed output; higher than initial best |
| 22 | `[0.72800000, 0.15500000, 0.73300000, 0.69400000, 0.05600000]` | `-0.6064718141181631` | Week 2 — Module 13.1 submission | No improvement; lower than Week 1 best |
| 23 | `[0.72000000, 0.17500000, 0.74500000, 0.69500000, 0.07500000]` | `-0.645207543215409` | Week 3 — Module 14.1 submission | No improvement; lower than the Week 1 best |
| 24 | `[0.53961300, 0.31848100, 0.40742200, 0.37420900, 0.54171800]` | `-1.2018003679754843` | Week 4 — Module 15.1 submission | No improvement; lower than the previous best |
| 25 | `[0.81100200, 0.52872000, 0.43691800, 0.49260300, 0.01479600]` | `-1.1616262389136862` | Week 5 — Module 16.1 submission | No improvement; lower than previous best |
| 26 | `[0.40872700, 0.19662100, 0.75246300, 0.68204800, 0.11037600]` | `-0.40462988169177844` | Week 6 — Module 17.1 submission | New best observed output; higher than previous best |
| 27 | `[0.23996900, 0.16432600, 0.74996800, 0.24019000, 0.04656300]` | `-0.9835920364008406` | Week 7 — Module 18.1 submission | No improvement; lower than previous best |
| 28 | `[0.42500000, 0.21000000, 0.73500000, 0.66500000, 0.12500000]` | `-0.33452830903563097` | Week 8 — Module 19.1 submission | New best observed output; higher than previous best |
| 29 | `[0.42600000, 0.21100000, 0.73600000, 0.66600000, 0.12600000]` | `-0.4855003884904683` | Week 9 — Module 20.1 submission | No improvement; lower than previous best |
| 30 | `[0.42400000, 0.20900000, 0.73400000, 0.66400000, 0.12400000]` | `-0.41415025220881585` | Week 10 — Module 21.1 submission | No improvement; higher than Week 9 but below Week 8 best |
| 31 | `[0.64494500, 0.31161800, 0.16160600, 0.72700400, 0.32830600]` | `-1.019454583870667` | Week 11 — Module 22.1 submission | No improvement; lower than previous best |
| 32 | `[0.862976, 0.369039, 0.664072, 0.036960, 0.172635]` | `-1.208383717` | Week 12 — Module 23.1 submission (Thompson Sampling) | No improvement; below the previous best-observed output |
| 33 | `[0.365629, 0.158600, 0.764420, 0.685687, 0.095513]` | `-0.417564300048055` | Week 13 — Module 24.1 submission (UCB) | No improvement; below Week 8 best observed output |

### **Function 7 — 6 input dimensions; 30 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.27262382, 0.32449536, 0.89710881, 0.83295115, 0.15406269, 0.79586362]` | `0.604432696` | Initial input | - |
| 2 | `[0.54300258, 0.92469390, 0.34156746, 0.64648585, 0.71844033, 0.34313266]` | `0.562753067` | Initial input | - |
| 3 | `[0.09083225, 0.66152938, 0.06593091, 0.25857701, 0.96345285, 0.64026540]` | `0.007503237` | Initial input | - |
| 4 | `[0.11886697, 0.61505494, 0.90581639, 0.85530030, 0.41363143, 0.58523563]` | `0.061424303` | Initial input | - |
| 5 | `[0.63021764, 0.83809690, 0.68001305, 0.73189509, 0.52673671, 0.34842921]` | `0.273046801` | Initial input | - |
| 6 | `[0.76491917, 0.25588292, 0.60908422, 0.21807904, 0.32294277, 0.09579366]` | `0.083746572` | Initial input | - |
| 7 | `[0.05789554, 0.49167222, 0.24742222, 0.21811844, 0.42042833, 0.73096984]` | `1.364968304` | Initial best observed input/output | Best among initial observations |
| 8 | `[0.19525188, 0.07922665, 0.55458046, 0.17056682, 0.01494418, 0.10703171]` | `0.092644955` | Initial input | - |
| 9 | `[0.64230298, 0.83687455, 0.02179269, 0.10148801, 0.68307083, 0.69241640]` | `0.017869599` | Initial input | - |
| 10 | `[0.78994255, 0.19554501, 0.57562333, 0.07365919, 0.25904917, 0.05109986]` | `0.033564936` | Initial input | - |
| 11 | `[0.52849733, 0.45742436, 0.36009569, 0.36204551, 0.81689098, 0.63747637]` | `0.073516304` | Initial input | - |
| 12 | `[0.72261522, 0.01181284, 0.06364591, 0.16517311, 0.07924415, 0.35995166]` | `0.206309698` | Initial input | - |
| 13 | `[0.07566492, 0.33450212, 0.13273274, 0.60831236, 0.91838592, 0.82233079]` | `0.008825634` | Initial input | - |
| 14 | `[0.94245084, 0.37743962, 0.48612233, 0.22879108, 0.08263175, 0.71195755]` | `0.268400317` | Initial input | - |
| 15 | `[0.14864702, 0.03394336, 0.72880565, 0.31606646, 0.02176938, 0.51691776]` | `0.611525528` | Initial input | - |
| 16 | `[0.81711239, 0.54816823, 0.10334758, 0.12436955, 0.72823482, 0.44967361]` | `0.014798183` | Initial input | - |
| 17 | `[0.41762629, 0.06409998, 0.24566877, 0.55904080, 0.19153138, 0.25464092]` | `0.274892508` | Initial input | - |
| 18 | `[0.72628566, 0.46489581, 0.92457051, 0.80724540, 0.63543840, 0.14341787]` | `0.066763247` | Initial input | - |
| 19 | `[0.31981043, 0.52009759, 0.29067775, 0.87670668, 0.49503469, 0.61908250]` | `0.042118355` | Initial input | - |
| 20 | `[0.87987128, 0.39796199, 0.00363456, 0.95699064, 0.26451373, 0.11486924]` | `0.002701465` | Initial input | - |
| 21 | `[0.54124078, 0.63140314, 0.03190205, 0.44998156, 0.79865282, 0.63370429]` | `0.018209073` | Initial input | - |
| 22 | `[0.22634792, 0.11502581, 0.82474966, 0.94538372, 0.90531153, 0.95101392]` | `0.007016028` | Initial input | - |
| 23 | `[0.68685257, 0.04101721, 0.00757301, 0.28500900, 0.69156848, 0.65554290]` | `0.100506611` | Initial input | - |
| 24 | `[0.17597754, 0.62441650, 0.29554198, 0.46955276, 0.09776977, 0.72814108]` | `0.475395516` | Initial input | - |
| 25 | `[0.88164674, 0.20445019, 0.41447436, 0.42038468, 0.26491501, 0.73066019]` | `0.675141631` | Initial input | - |
| 26 | `[0.06661051, 0.52804507, 0.81609520, 0.96101714, 0.08650933, 0.77778822]` | `0.516457219` | Initial input | - |
| 27 | `[0.93246638, 0.48881189, 0.25860774, 0.95624344, 0.19042781, 0.51985176]` | `0.00377748` | Initial input | - |
| 28 | `[0.84686697, 0.14242917, 0.06066859, 0.75629213, 0.55239830, 0.08130609]` | `0.003134333` | Initial input | - |
| 29 | `[0.80628208, 0.32412237, 0.72607601, 0.14871213, 0.71937640, 0.36288398]` | `0.021342523` | Initial input | - |
| 30 | `[0.47682313, 0.34094195, 0.01433523, 0.88013956, 0.99865470, 0.07966402]` | `0.095411159` | Initial input | - |
| 31 | `[0.10000000, 0.50000000, 0.25000000, 0.25000000, 0.45000000, 0.70000000]` | `1.308406238` | Week 1 — Module 12.1 submission | No improvement; lower than initial best |
| 32 | `[0.05700000, 0.49200000, 0.24800000, 0.21800000, 0.42100000, 0.73100000]` | `1.3602095790970847` | Week 2 — Module 13.1 submission | No improvement; lower than initial best |
| 33 | `[0.06200000, 0.48900000, 0.25000000, 0.22200000, 0.41800000, 0.72800000]` | `1.4063113239014837` | Week 3 — Module 14.1 submission | New best observed output; higher than the previous best |
| 34 | `[0.07306000, 0.20621900, 0.85507400, 0.25528900, 0.37656400, 0.64969600]` | `1.8049588843273305` | Week 4 — Module 15.1 submission | New best observed output; higher than previous best |
| 35 | `[0.04129200, 0.61059900, 0.76281800, 0.29656400, 0.37272100, 0.69518000]` | `1.0997446993412787` | Week 5 — Module 16.1 submission | No improvement; lower than previous best |
| 36 | `[0.06556500, 0.07606100, 0.07166200, 0.23599300, 0.35933500, 0.79956800]` | `1.9019469938623517` | Week 6 — Module 17.1 submission | New best observed output; higher than previous best |
| 37 | `[0.09000900, 0.03578500, 0.56942100, 0.24809000, 0.34807900, 0.45964100]` | `2.1493219927147833` | Week 7 — Module 18.1 submission | New best observed output; higher than previous best |
| 38 | `[0.09500000, 0.04200000, 0.56000000, 0.25500000, 0.35500000, 0.47000000]` | `2.2382263170725434` | Week 8 — Module 19.1 submission | New best observed output; higher than previous best |
| 39 | `[0.09600000, 0.04300000, 0.56100000, 0.25600000, 0.35600000, 0.47100000]` | `2.2448460219898605` | Week 9 — Module 20.1 submission | New best observed output; higher than previous best |
| 40 | `[0.09700000, 0.04400000, 0.56200000, 0.25700000, 0.35700000, 0.47200000]` | `2.2512914404139366` | Week 10 — Module 21.1 submission | New best observed output; higher than previous best |
| 41 | `[0.17340700, 0.15263200, 0.16220800, 0.24301700, 0.35133000, 0.55867700]` | `2.444720341293392` | Week 11 — Module 22.1 submission | New best observed output; higher than previous best |
| 42 | `[0.115165, 0.144665, 0.342473, 0.333843, 0.366557, 0.607234]` | `2.788734991` | Week 12 — Module 23.1 submission (LogEI) | New best observed output; higher than previous best |
| 43 | `[0.006517, 0.101678, 0.024822, 0.426679, 0.343838, 0.626474]` | `1.6913971153606657` | Week 13 — Module 24.1 submission (LogEI) | No improvement; below Week 12 best observed output |

### **Function 8 — 8 input dimensions; 40 original observations**

| Observation | Input combination | Output | Input type | Observations |
|---:|---|---:|---|---|
| 1 | `[0.60499445, 0.29221502, 0.90845275, 0.35550624, 0.20166872, 0.57533801, 0.31031095, 0.73428138]` | `7.398721101` | Initial input | - |
| 2 | `[0.17800696, 0.56622265, 0.99486184, 0.21032501, 0.32015266, 0.70790879, 0.63538449, 0.10713163]` | `7.005227362` | Initial input | - |
| 3 | `[0.00907698, 0.81162615, 0.52052036, 0.07568668, 0.26511183, 0.09165169, 0.59241515, 0.36732026]` | `8.459481616` | Initial input | - |
| 4 | `[0.50602816, 0.65373012, 0.36341078, 0.17798105, 0.09372830, 0.19742533, 0.75582690, 0.29247234]` | `8.284007811` | Initial input | - |
| 5 | `[0.35990926, 0.24907568, 0.49599717, 0.70921498, 0.11498719, 0.28920692, 0.55729515, 0.59388173]` | `8.606116791` | Initial input | - |
| 6 | `[0.77881834, 0.00341950, 0.33798313, 0.51952778, 0.82090699, 0.53724669, 0.55134710, 0.66003209]` | `8.541747924` | Initial input | - |
| 7 | `[0.90864932, 0.06224970, 0.23825955, 0.76660355, 0.13233596, 0.99024381, 0.68806782, 0.74249594]` | `7.327434576` | Initial input | - |
| 8 | `[0.58637144, 0.88073573, 0.74502075, 0.54603485, 0.00964888, 0.74899176, 0.23090707, 0.09791562]` | `7.299872047` | Initial input | - |
| 9 | `[0.76113733, 0.85467239, 0.38212433, 0.33735198, 0.68970832, 0.30985305, 0.63137968, 0.04195607]` | `7.957874742` | Initial input | - |
| 10 | `[0.98493320, 0.69950626, 0.99888550, 0.18014846, 0.58014315, 0.23108719, 0.49082694, 0.31368272]` | `5.59219339` | Initial input | - |
| 11 | `[0.11207131, 0.43773566, 0.59659878, 0.59277563, 0.22698177, 0.41010452, 0.92123758, 0.67475276]` | `7.854540991` | Initial input | - |
| 12 | `[0.79188751, 0.57619134, 0.69452836, 0.28342378, 0.13675546, 0.27916186, 0.84276726, 0.62532792]` | `6.791985783` | Initial input | - |
| 13 | `[0.14355030, 0.93741452, 0.23232482, 0.00904349, 0.41457893, 0.40932517, 0.55377852, 0.20584080]` | `8.976554022` | Initial input | - |
| 14 | `[0.76991655, 0.45875909, 0.55900044, 0.69460444, 0.50319902, 0.72834638, 0.78425353, 0.66313109]` | `7.379082904` | Initial input | - |
| 15 | `[0.05644741, 0.06595555, 0.02292868, 0.03878647, 0.40393544, 0.80105533, 0.48830701, 0.89308498]` | `9.598482003` | Initial best observed input/output | Best among initial observations |
| 16 | `[0.86243745, 0.48273382, 0.28186940, 0.54410223, 0.88749026, 0.38265469, 0.60190199, 0.47646169]` | `8.159983192` | Initial input | - |
| 17 | `[0.35151190, 0.59006494, 0.90943630, 0.67840835, 0.21282566, 0.08846038, 0.41015300, 0.19572429]` | `7.131623966` | Initial input | - |
| 18 | `[0.73590364, 0.03461189, 0.72803027, 0.14742652, 0.29574314, 0.44511731, 0.97517969, 0.37433978]` | `6.767962535` | Initial input | - |
| 19 | `[0.68029397, 0.25510465, 0.86218799, 0.13439582, 0.32632920, 0.28790687, 0.43501048, 0.36420013]` | `7.433744072` | Initial input | - |
| 20 | `[0.04432925, 0.01358149, 0.25819824, 0.57764416, 0.05127992, 0.15856307, 0.59103012, 0.07795293]` | `9.013075146` | Initial input | - |
| 21 | `[0.77834548, 0.75114565, 0.31414221, 0.90298577, 0.33538166, 0.38632267, 0.74897249, 0.98875510]` | `7.310893815` | Initial input | - |
| 22 | `[0.89888711, 0.52364170, 0.87678325, 0.21869645, 0.90026089, 0.28276624, 0.91107791, 0.47239822]` | `5.841067313` | Initial input | - |
| 23 | `[0.14512029, 0.11932754, 0.42088822, 0.38760861, 0.15542283, 0.87517163, 0.51055967, 0.72861058]` | `9.141639493` | Initial input | - |
| 24 | `[0.33895442, 0.56693202, 0.37675110, 0.09891573, 0.65945169, 0.24554809, 0.76248278, 0.73215347]` | `8.817558441` | Initial input | - |
| 25 | `[0.17615002, 0.29396143, 0.97567997, 0.79393631, 0.92340076, 0.03084229, 0.80325452, 0.59589758]` | `6.451943125` | Initial input | - |
| 26 | `[0.02894663, 0.02827906, 0.48137155, 0.61317460, 0.67266045, 0.02211341, 0.60148330, 0.52488505]` | `8.830745046` | Initial input | - |
| 27 | `[0.19263987, 0.63067728, 0.41679584, 0.49052929, 0.79608602, 0.65456706, 0.27624119, 0.29551759]` | `9.344274281` | Initial input | - |
| 28 | `[0.94318502, 0.21885062, 0.72118408, 0.42459707, 0.98690200, 0.53518298, 0.71474318, 0.96009372]` | `6.887846394` | Initial input | - |
| 29 | `[0.53272140, 0.83369260, 0.07139900, 0.11681148, 0.73069311, 0.93737559, 0.86650798, 0.12790200]` | `8.042212542` | Initial input | - |
| 30 | `[0.44709584, 0.84395253, 0.72954612, 0.63915138, 0.40928714, 0.13264569, 0.03590888, 0.44683847]` | `7.692368046` | Initial input | - |
| 31 | `[0.38222497, 0.55713584, 0.85310163, 0.33379569, 0.26572127, 0.48087292, 0.23764706, 0.76863196]` | `7.923758772` | Initial input | - |
| 32 | `[0.53281953, 0.86230848, 0.53826712, 0.04944293, 0.71970119, 0.90670590, 0.10823094, 0.52534791]` | `8.421759238` | Initial input | - |
| 33 | `[0.39486519, 0.33180167, 0.74075430, 0.69786172, 0.73740444, 0.78377681, 0.25449546, 0.87114551]` | `8.2780624` | Initial input | - |
| 34 | `[0.98594539, 0.87305363, 0.07039262, 0.05358729, 0.73415296, 0.52025852, 0.81104004, 0.10336036]` | `7.113457164` | Initial input | - |
| 35 | `[0.96457339, 0.97397979, 0.66375335, 0.66221599, 0.67312167, 0.90523762, 0.45887462, 0.56091750]` | `6.402588415` | Initial input | - |
| 36 | `[0.47207071, 0.16820264, 0.08642757, 0.45265551, 0.48061922, 0.62243949, 0.92897446, 0.11253627]` | `8.472936317` | Initial input | - |
| 37 | `[0.85600695, 0.63889370, 0.32619202, 0.66850311, 0.24029837, 0.21029889, 0.16754636, 0.96358986]` | `7.977684585` | Initial input | - |
| 38 | `[0.81003174, 0.63504604, 0.26954758, 0.86960534, 0.66192159, 0.25225873, 0.76567003, 0.89054867]` | `7.460872195` | Initial input | - |
| 39 | `[0.79625252, 0.00703653, 0.35569738, 0.48756605, 0.74051962, 0.70665010, 0.99291449, 0.38173437]` | `7.436593527` | Initial input | - |
| 40 | `[0.48124533, 0.10246072, 0.21948594, 0.67732237, 0.24750919, 0.24434086, 0.16382453, 0.71596164]` | `9.183005245` | Initial input | - |
| 41 | `[0.10000000, 0.10000000, 0.05000000, 0.05000000, 0.40000000, 0.80000000, 0.50000000, 0.90000000]` | `9.6093` | Week 1 — Module 12.1 submission | New best observed output |
| 42 | `[0.05600000, 0.06600000, 0.02300000, 0.03900000, 0.40400000, 0.80100000, 0.48800000, 0.89300000]` | `9.5989221` | Week 2 — Module 13.1 submission | No improvement; lower than Week 1 best |
| 43 | `[0.06000000, 0.07000000, 0.02700000, 0.04200000, 0.40400000, 0.80200000, 0.49000000, 0.89400000]` | `9.6004534` | Week 3 — Module 14.1 submission | Higher than Week 2 output, but lower than the Week 1 best |
| 44 | `[0.15911100, 0.14024000, 0.18386000, 0.04194000, 0.96317900, 0.43676600, 0.31443200, 0.46416400]` | `9.9271901204439` | Week 4 — Module 15.1 submission | New best observed output; higher than previous best |
| 45 | `[0.21677600, 0.12902800, 0.05589700, 0.01120800, 0.99628200, 0.32006600, 0.06429900, 0.93915100]` | `9.8365785047729` | Week 5 — Module 16.1 submission | No improvement; lower than previous best |
| 46 | `[0.00996700, 0.04628900, 0.05366800, 0.08776100, 0.96734900, 0.86462700, 0.04803800, 0.58560500]` | `9.758517416988` | Week 6 — Module 17.1 submission | No improvement; lower than previous best |
| 47 | `[0.20275400, 0.07598500, 0.23292700, 0.05610000, 0.90298400, 0.50005500, 0.23223900, 0.84036100]` | `9.9196469963289` | Week 7 — Module 18.1 submission | No improvement; lower than previous best |
| 48 | `[0.16500000, 0.14500000, 0.19000000, 0.04800000, 0.95500000, 0.44500000, 0.32000000, 0.45500000]` | `9.924381` | Week 8 — Module 19.1 submission | No improvement; lower than previous best |
| 49 | `[0.14500000, 0.12500000, 0.17000000, 0.05000000, 0.96000000, 0.45000000, 0.33000000, 0.47000000]` | `9.929735` | Week 9 — Module 20.1 submission | New best observed output; higher than previous best |
| 50 | `[0.14400000, 0.12400000, 0.16900000, 0.05100000, 0.96100000, 0.45100000, 0.33100000, 0.47100000]` | `9.9297404` | Week 10 — Module 21.1 submission | New best observed output; marginally higher than Week 9 best |
| 51 | `[0.00146900, 0.08001400, 0.19069000, 0.14990400, 0.74001300, 0.49125900, 0.15368500, 0.89135600]` | `9.9499807908769` | Week 11 — Module 22.1 submission | New best observed output; higher than previous best |
| 52 | `[0.157733, 0.206295, 0.151462, 0.184772, 0.773321, 0.613979, 0.222459, 0.935999]` | `9.961928287` | Week 12 — Module 23.1 submission (UCB) | New best observed output; higher than previous best |
| 53 | `[0.101583, 0.145266, 0.130728, 0.448564, 0.868995, 0.519151, 0.153558, 0.688642]` | `9.9029841504601` | Week 13 — Module 24.1 submission (UCB) | No improvement; below Week 12 best observed output |

## Week 10 — Module 21.1 update

> Week 10 actual portal inputs and outputs have been appended chronologically for all eight functions. The record retains every original observation and all ten weekly submissions. Updated observation totals: F1 20, F2 20, F3 25, F4 40, F5 30, F6 30, F7 40 and F8 50.

> All eight functions are maximisation problems. Week 10 established four new cumulative best-observed outputs: F1, F5, F7 and F8. Functions F2, F3, F4 and F6 did not exceed their previous cumulative bests. F4 and F6 improved over their Week 9 outputs but remained below their respective incumbent bests. These are best-observed values, not verified global optima.

## Week 11 — Module 22.1 update

> Week 11 actual portal inputs and outputs have been appended chronologically for all eight functions. The record retains every original observation and all eleven weekly submissions. Updated observation totals: F1 21, F2 21, F3 26, F4 41, F5 31, F6 31, F7 41 and F8 51.

> All eight functions are maximisation problems. Week 11 established four new cumulative best-observed outputs: F4, F5, F7 and F8. F2 and F3 improved relative to their Week 10 outputs but did not exceed their earlier cumulative bests. F1 and F6 did not improve on their Week 10 results. These are best-observed values, not verified global optima.
## Week 12 — Module 23.1 update

> Week 12 actual portal outputs and the submitted Module 23.1 inputs have been appended chronologically for all eight functions. The cumulative record now contains 271 observations: F1 22, F2 22, F3 27, F4 42, F5 32, F6 32, F7 42 and F8 52.

> All eight functions remain maximisation problems. Week 12 established two new cumulative best-observed outputs: F7 and F8. F1–F6 did not exceed their previous cumulative bests. All original observations and weekly evaluations have been retained, including results that did not improve the incumbent. Best observed does not mean the global optimum is known.


## Week 13 — Module 24.1 update

> Week 13 portal inputs and actual outputs have been appended for all eight functions. The cumulative record now contains 279 observations: F1 23, F2 23, F3 28, F4 43, F5 33, F6 33, F7 43 and F8 53.

> All eight objectives are maximisation problems. Week 13 established one new cumulative best, for F3. F1, F2, F4, F5, F6, F7 and F8 did not exceed their previous best-observed outputs. Best observed does not mean the global optimum is known.
