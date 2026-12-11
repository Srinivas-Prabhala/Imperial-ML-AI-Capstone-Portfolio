# Project data

This folder contains the observations used in the Black-Box Optimisation capstone. It separates the supplied starting observations from the records accumulated during the 13 weekly submissions.

## Folder contents

```text
data/
├── README.md
├── initial/
│   └── initial_data_points_by_function.md
└── cumulative/
    ├── all_observations.csv
    ├── week_01_module_12.1/
    ├── week_02_module_13.1/
    ├── ...
    └── week_13_module_24.1/
```

### Initial observations

`initial/initial_data_points_by_function.md` records the supplied starting observations, grouped by function. Each row keeps an input vector with its corresponding output, and each function’s best initial observation is identified. The input and output values are kept together so their pairing remains clear.

### Weekly cumulative records

Each folder under `cumulative/week_XX_module_YY/` contains that week’s cumulative Markdown record. These records preserve the dataset as it stood at that point in the project and provide a week-by-week audit trail.

### Consolidated observations

`cumulative/all_observations.csv` provides one machine-readable row per observation: 175 initial observations and 104 portal evaluations across 13 weeks. The columns identify the function, dimensionality, observation period and module; store coordinates in `input_1` through `input_8` (unused dimensions are blank); and record the output and best-so-far values.

For function descriptions, dimensions, and discussion of the results, see [`../docs/dataset_datasheet.md`](../docs/dataset_datasheet.md). For the methods used to select weekly queries, see [`../docs/strategy_history.md`](../docs/strategy_history.md).
