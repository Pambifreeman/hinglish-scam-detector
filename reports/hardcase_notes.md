# Hard-case data fix (Part 7B)

- Added 222 LLM-written targeted messages (legit with links, legit alerts, scam warnings, scam alerts without links,
  look-alike scam links), repeated 0/1/5/10 times, HingBERT fine-tuned, 3 seeds each.
- Gold v1 balanced accuracy 0.670 -> 0.792 (x1) / 0.824 (x5) / 0.801 (x10); false alarms 0.522 -> 0.205 at x5;
  recall 0.862 -> 0.852. Public test (capped) unchanged at ~0.963.
- Independent human-written dev_hard (60 msgs): balanced accuracy 0.519 -> 0.634 at x5; false alarms 0.852 -> 0.620.
  Still weak on legit_link (0.42), legit_alert (0.50), scam_warning (0.33), seed 42.
- Gold likely overstates the gain: the augmentation and gold are both LLM-written, and the categories were
  chosen after seeing gold errors. dev_hard (human) is the more honest estimate but has only 60 messages.
- Same data with the TF-IDF baseline: gold 0.656 -> 0.720 at x5. The transformer benefits more once the data covers the cases.
- Side effect: Hinglish promos missed more often (gold promo_hin 0.96 -> 0.76).
- Next priority: human-written data (gold v2 / more dev data), plus obfuscation robustness.
