# Data notes

## Public mix v1 (not included)
Built from the ScamShield compilation: UCI SMS Spam, Smishing dataset, Indian telecom SMS, a synthetic Indian-scam set, and a template-generated
Hinglish scam set (capped at 3 messages per underlying sentence because it contains only a few hundred distinct lines).
Label: 1 = unwanted (scam or promo), 0 = legit. Source licenses: [copy each from its dataset card].

## data/gold/gold_test_v1.csv (326 messages, frozen 2026-11-06)
183 unwanted (118 scam, 65 promo), 143 legit. Columns: text, label, type, tag, origin, has_link, max_sim_to_train.
`origin`: 17 written by the author, 309 LLM-generated or LLM-varied. Roughly a third Hinglish (rough estimate).
Fake links and numbers throughout. Never use for training or tuning.

## data/train_aug/targeted_aug_v1.csv (222 messages)
158 legit and 64 unwanted, in 8 categories (legit links, alerts, urgent-but-genuine, scam warnings, casual money chat,
scam alerts without links, scams with look-alike links, links in casual chat). LLM-written; [reviewed and edited by the author: yes/no].
Checked against gold and the training data: highest similarity 0.68, none above 0.8.

## data/dev/dev_hard_v1.csv (60 messages)
Real-world messages: about 20 received by the author on their own phone (personal details removed) and the rest reproduced or adapted
from public government scam advisories (see the `source` column). 12 each of legit_link, legit_alert, scam_warning, scam_alert_nolink,
scam_link_lookalike; at least half Hinglish. Live links replaced with inert look-alikes.
Caveats: tiny; legit messages come from one person's inbox, and advisory scams are the classic examples authorities choose to publish.
Checked against train, gold, and the augmentation set: highest similarity 0.76, none above 0.8.

## Caveats
Small and synthetic or LLM-assisted; not representative of real message traffic. Intended for research and education.
