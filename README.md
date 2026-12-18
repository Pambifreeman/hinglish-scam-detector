# Hinglish Scam & Spam Detector

Detects unwanted messages (scams and promotional spam) in English and Roman-script Hinglish, and documents how to evaluate
such a model honestly.

**Demo:** [https://pambifreeman404-hinglish-scam-detector-demo.hf.space/?logs=container&__theme=system&deep_link=p_Wtm5GGucs](https://huggingface.co/spaces/pambifreeman404/hinglish-scam-detector-demo) · 
**Model:** [pambifreeman404/hinglish-scam-detector](https://huggingface.co/pambifreeman404/hinglish-scam-detector) ·
**Status:** research demo, not a security product

## What I found
1. **A widely used public Hinglish scam dataset is almost entirely repetition.** Its 10,000 rows contain only 743 unique texts
   (334 distinct sentences once greetings are removed). A random train/test split scored a perfect 100%, because 99.4% of the test texts
   were already in training.
2. **On a cleaned, near-duplicate-safe mix of public data, a simple TF-IDF model scored 72% accuracy on the full test split,** dominated by a
   few large template families of legit messages. Capping each family at 5 rows gives a fairer balanced accuracy of about 0.95.
3. **That 0.95 did not carry over.** On a harder, independent test set it fell to 0.66. Frozen and fine-tuned HingBERT and XLM-R were all
   within noise of the baseline there. The gap was in the training data: legit messages with links or alert wording barely existed.
4. **Targeted hard-case data fixed most of it on the hard set:** false alarms fell from 52% to 20% with recall essentially unchanged
   (0.86 to 0.85) and public-test performance unchanged. On 60 real-world messages the gain was smaller (balanced accuracy 0.52 to 0.63),
   so the improvement on the LLM-assisted hard set is optimistic.
5. **Disguised text mainly caused false alarms:** spaced letters or leetspeak made legit messages look unwanted (up to 36% false alarms).
   A simple normalizer removes the effect and leaves clean-text results unchanged.

## Results
Balanced accuracy (mean of recall and the share of legit messages left alone).

| Stage | Public test (capped) | Gold v1 (326) | dev_hard (60 real-world) |
|---|---|---|---|
| Always guess one class | 0.500 | 0.500 | n/a |
| TF-IDF characters + logistic regression | 0.951 | 0.656 | 0.479 |
| Frozen HingBERT + logistic regression | 0.950 | 0.689 | not measured |
| Fine-tuned HingBERT (3 seeds) | 0.963 | 0.670 | 0.519 |
| + targeted hard-case data x5 (3 seeds) | 0.963 | 0.824 | 0.634 |
| Shipped model (one seed, with normalizer) | 0.960 | 0.827 | 0.660 |

Gold has roughly ±0.05 sampling noise and dev_hard about ±0.1. Rows used slightly different training sets, which moved gold by about 0.02.
Confidence intervals and per-tag breakdowns are in `reports/`.

## How it works
Text, then a normalizer (undoes spaced letters, `a_b_c`, and leetspeak), then a fine-tuned HingBERT, then a label (unwanted or legit).
Training data: ScamShield compilation (English SMS plus largely synthetic Hinglish), de-duplicated and grouped so near-duplicates stay on one
side of the split, plus 222 targeted LLM-written hard cases repeated 5 times.

## Data
| Dataset | Size | Source | Used for |
|---|---|---|---|
| Public mix v1 | 10,705 messages (7,154 train / 1,485 val / 2,066 test) | ScamShield compilation of public SMS datasets | Training, validation, public test |
| Targeted augmentation v1 | 222 messages | LLM-written | Training (repeated 5x) |
| dev_hard v1 | 60 messages | Real-world messages: received by the author (personal details removed) and reproduced from public government scam advisories | Choosing the augmentation weight |
| Gold v1 | 326 messages | Author-seeded (17 hand-written) and LLM-expanded (309) | Final evaluation only |

- Public mix is not redistributed. `notebooks/02-data-audit.ipynb` rebuilds it, with exact deduplication, near-duplicate grouping,
  and capped template families. See `reports/data_audit_notes.md`.
- Gold and dev_hard were never used for training. The augmentation categories were chosen after looking at gold's error patterns,
  so gold is no longer a fully blind test. dev_hard is the more independent check but has only 60 messages.
- Details and column descriptions: `data/README.md`.

## Repository guide
| Path | Contents |
|---|---|
| `notebooks/01` to `08` | Setup, data audit, baselines, frozen embeddings, fine-tuning, evaluation, hard-case fix, robustness, publishing |
| `reports/` | Metrics, confidence intervals, and notes from each stage |
| `data/` | Gold, dev, and augmentation sets |
| `src/normalize.py` | Text normalizer |
| `app/` | Demo app code |

## Limitations
- On a small set of real-world messages, the model still flags about half of the legit hard cases (bank alerts, links, urgent reminders).
- Public Hinglish training data is mostly synthetic; gold is LLM-assisted; the real-world set has only 60 messages.
- Promotional spam and scams are one class. No handling of look-alike Unicode, hidden characters, or text in images.
- Not for automatic blocking or security decisions.
- On the 60 real-world messages, 20 of 36 legit messages were flagged (56%), mostly official-sounding service reminders (often in Hinglish),
  operator and fintech notices, and scam advisories; a few were marketing-flavored messages on the boundary of the "unwanted" definition.
- Scams in the real-world set were caught well (21 of 24), so the weakness is false alarms rather than missed scams.

## Credits
HingBERT (L3Cube, CC BY 4.0): Nayak & Joshi (2022), https://aclanthology.org/2022.wildre-1.2.
ScamShield dataset (sidzzz07, MIT on its Hugging Face page). Code: MIT.
