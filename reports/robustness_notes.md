# Robustness notes (Part 7C)

Model: HingBERT + targeted data x5, seed 42. Perturbations are synthetic (our own generator); the normalizer
was written after viewing gold's obfuscated messages, so those results are not independent.

| Variant (capped public test) | Recall | False alarms | Balanced acc. | With normalization: recall / false alarms / balanced acc. |
|---|---|---|---|---|
| clean | 0.971 | 0.052 | 0.960 | 0.971 / 0.052 / 0.960 |
| spaced letters | 0.906 | 0.141 | 0.882 | 0.971 / 0.052 / 0.960 |
| dots/underscores/dashes | 0.951 | 0.364 | 0.793 | 0.964 / 0.046 / 0.959 |
| leetspeak | 0.917 | 0.149 | 0.884 | 0.981 / 0.093 / 0.944 |
| leetspeak + spaced | 0.881 | 0.243 | 0.819 | 0.977 / 0.075 / 0.951 |

- Disguise mainly raised false alarms (legit text with odd formatting flagged as unwanted), up to 36%.
- Normalization changes clean text by 0 (public test, dev_hard) and by -0.002 balanced accuracy on gold; gold obfuscated messages flagged 16/16 -> 15/16.
- Decision: adopt normalization as a preprocessing step. Limits: no coverage of look-alike Unicode, hidden characters, or text in images;
  short leet tokens are left unfixed; spaced words without a double-space boundary merge into one string.
