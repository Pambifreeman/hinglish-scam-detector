# Evaluation notes (Part 6)

- Training data: only 52 of 3,600 legit rows (1.4%) contain a link vs 24.3% of unwanted rows.
  Legit alert-style rows exist only as 741 templated Synthetic_Tier_C rows with no links.
- Gold v1 balanced accuracy (95% bootstrap CI, 2,000 resamples): HingBERT FT 0.672 [0.62-0.72],
  XLM-R FT 0.656 [0.61-0.70], TF-IDF chars baseline 0.656 [0.61-0.71].
  HingBERT minus baseline: +0.016 [-0.024, 0.054]; XLM-R minus baseline: -0.001 [-0.045, 0.044].
  No model is reliably better than the baseline on gold.
- Baseline trained on train only: 0.656; trained on train+val: 0.676. A 2-point swing from adding data.
- Threshold: validation-chosen threshold (5% false alarms) is 0.072; gold balanced accuracy is 0.672 at 0.5 and 0.673 at 0.072.
  Sweeping 0.5 to 0.99 on gold trades recall 0.869 -> 0.607 for false alarms 0.524 -> 0.238, with balanced accuracy flat at 0.67-0.68.
- Conclusion: the weakness is training-data coverage, not model choice or threshold.
