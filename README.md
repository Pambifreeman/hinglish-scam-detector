# hinglish-scam-detector
Problem: Detect scam and phishing messages written in Hinglish (Hindi-English mixed, Roman script).

Why it’s hard: word-counting models ignore meaning, and spelling tricks, code-mixing, and scam warnings can all fool them.

Approach: fine-tune pretrained language models and compare them against classical baselines.

Success measure: F1 metric on scam class and report on precision (of messages flagged as scams, how many really were) and recall (of real scams, how many were caught)

Gold test set: ~320 messages, seeded by hand and expanded with LLM-generated variations. Not real traffic. An origin column separates hand-written from LLM-assisted messages, and results are also reported on the hand-written subset.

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
- ## data/dev/dev_hard_v1.csv (60 messages)
Real-world messages: about 20 received by the author on their own phone (personal details removed) and the rest reproduced or adapted
from public government scam advisories (see the `source` column). 12 each of legit_link, legit_alert, scam_warning, scam_alert_nolink,
scam_link_lookalike; at least half Hinglish. Live links replaced with inert look-alikes.
Caveats: tiny; legit messages come from one person's inbox, and advisory scams are the classic examples authorities choose to publish.
Checked against train, gold, and the augmentation set: highest similarity 0.76, none above 0.8.
- Details and column descriptions: `data/README.md`.
