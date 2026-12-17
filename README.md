# Hinglish Scam & Spam Detector

Detects unwanted messages (scams and promotional spam) in English and Roman-script Hinglish, and documents what it takes
to evaluate such a model honestly.

**Demo:** https://pambifreeman404-hinglish-scam-detector-demo.hf.space/?logs=container&__theme=system&deep_link=p_Wtm5GGucs · 
**Model:** [pambifreeman404/hinglish-scam-detector](https://huggingface.co/pambifreeman404/hinglish-scam-detector) · 
**Status:** research demo, not a security product

## What I found
1. **The most-used public Hinglish scam dataset is almost entirely repetition.** 10,000 rows contain 743 unique texts (334 distinct
   sentences once greetings are removed). A random split scored 100% because 99.4% of test texts were already in training.
2. **With near-duplicate-safe splits, the same model scores ~72% accuracy,** and the strong classical baseline looked great on public
   data (balanced accuracy 0.95) but fell to 0.66 on a harder, independent set.
3. **Bigger models did not help on their own.** Frozen and fine-tuned HingBERT and XLM-R were all within noise of the baseline on
   the hard set. The gap was in the training data: legit messages with links or alert wording barely existed.
4. **Targeted hard-case data fixed most of it:** false alarms on the hard gold set fell from 52% to 21% with recall unchanged
   (0.86 → 0.85), public performance stayed the same. On 60 real-world messages the gain was smaller (balanced accuracy 0.52 → 0.63),
   so the gold improvement is optimistic.
5. **Disguised text was mostly a false-alarm problem:** spaced letters or leetspeak made legit messages look unwanted (false alarms up to 36%).
   A simple normalizer removes the effect without changing clean-text results.

## Results
[Paste the table from Step 2.] Confidence intervals and per-tag breakdowns are in `reports/`.

## How it works
Text → normalizer (undo spaced letters, `a_b_c`, leetspeak) → fine-tuned HingBERT → label (unwanted / legit).
Training data: ScamShield compilation (English SMS plus largely synthetic Hinglish), de-duplicated and grouped so near-duplicates stay
on one side of the split; 222 targeted LLM-written hard cases repeated 5x.

## Data
| Dataset | Size | Written by | Used for |
|---|---|---|---|
| Public mix v1 | 10,705 messages (7,154 train / 1,485 val / 2,066 test) | Public SMS spam datasets (compiled in `sidzzz07/scamshield-dataset`) | Training, validation, public test |
| Targeted augmentation v1 | 222 messages | LLM-written | Training (repeated 5x) |
| dev_hard v1 | 60 messages | Real life examples | Choosing the augmentation weight |
| Gold v1 | 326 messages | Author (17) and LLM-expanded (309) | Final evaluation only |

- Public mix is not redistributed here. `notebooks/02-data-audit.ipynb` rebuilds it from the sources, with exact deduplication,
  near-duplicate grouping, and capped template families. See `reports/data_audit_notes.md` for what was wrong with the raw data.
- Gold and dev_hard were never used for training. The augmentation categories were chosen after looking at gold's error patterns,
| dev_hard v1 | 60 messages | Real-world messages: [N1] received by the author (personal details removed) and [N2] reproduced or adapted from public government scam advisories | Choosing the augmentation weight |
- Details and column descriptions: `data/README.md`.

## Repository guide
| Path | Contents |
|---|---|
| `notebooks/01`-`08` | Setup, data audit, baselines, frozen embeddings, fine-tuning, evaluation, hard-case fix, robustness, publishing |
| `reports/` | Metrics, confidence intervals, and notes from each stage |
| `data/` | Gold, dev, and augmentation sets (see `data/README.md`) |
| `src/normalize.py` | Text normalizer |
| `app/` | Demo app code |

## Limitations
- On a small set of real-world messages, the model still flags about half of the legit hard cases (bank alerts, links, urgent reminders).
- Public Hinglish training data is mostly synthetic; gold is LLM-assisted; the real-world set has only 60 messages from one inbox and public advisories.
- Promotional spam and scams are one class. No handling of look-alike Unicode, hidden characters, or text in images.
- Not for automatic blocking or security decisions.

## Credits
HingBERT (L3Cube, CC BY 4.0): Nayak & Joshi (2022), https://aclanthology.org/2022.wildre-1.2. ScamShield dataset (sidzzz07, MIT on its page).
Code: MIT.
