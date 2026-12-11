# Supporting Plot

## Capstone optimisation progress

The chart summarises the initial best observed output and the actual portal output from each of the 13 weeks for Functions F1–F8. Each panel uses its own output scale because the functions’ outputs have different ranges.

- Green diamond: initial best observed value.
- Orange circles: actual weekly portal outputs.
- Blue step line: best observed value reached so far.
- Dotted vertical line: transition to Week 12, when Thompson Sampling and LogEI were introduced.

Higher values are better for all eight functions. The chart shows best observed values; it does not establish that a global optimum was found.

![Capstone optimisation progress across 13 weeks](capstone-optimisation-progress-13-weeks.png)

## Regenerate the chart

The plotting script uses NumPy and Matplotlib. From this folder, run:

```bash
python plot_capstone_progress.py
```

The script writes `capstone-optimisation-progress-13-weeks.png` beside itself, replacing the existing image.

The current script has the initial bests and Week 1–13 portal outputs embedded in it, based on the Week 13 cumulative record. It does not read `all_observations.csv`. If the cumulative data changes, update the values in `plot_capstone_progress.py` and regenerate the image; check those values against the cumulative records before publishing.
