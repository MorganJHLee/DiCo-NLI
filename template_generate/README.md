# Using the sentence CSVs

`output/sentences_train_track1.csv` (1,760 pairs) and `output/sentences_dev_track1.csv` (383 pairs) contain one row per English phrase pair.
Each phrase has been put into a sentence template, so an ordinary sentence-level NLI model can classify it.

`text_a` and `text_b` are `text1` and `text2` of the pair's `__original` instance.

## Columns

| Column | Meaning |
|---|---|
| `pair_id`, `split` | as in the official data |
| `text_a`, `text_b` | the original phrases |
| `sent_a`, `sent_b` | **the sentences to run the NLI model on** |
| `rule_hint` | empty, or `PP_ENTAILS_OBJECT:a` / `PP_ENTAILS_OBJECT:b` (see step 3) |
| `pair_type` | the two phrases' slots: `E` entity, `PP` prepositional phrase, `M` other modifier, `C` clause. For example `E-E`, `PP-PP`, `E-PP` |
| `flags` | `low_confidence`: a phrase's type was uncertain. `mixed_frames`: the two sentences use different templates |
| `domain` | rough guess: `caption` (image caption) or `headline` (news) |
| `class_a`, `class_b`, `slot_a`, `slot_b` | phrase type details, for error analysis |
| `gold_label` | gold label of the original direction. For analysis only; never use it to predict |

Example rows:

| text_a | text_b | sent_a | sent_b |
|---|---|---|---|
| on a snowy mountain | on a mountain | There is someone on a snowy mountain. | There is someone on a mountain. |
| is running | run | There is someone running. | There is someone running. |
| a car | in a classic car | There is a car. | There is a classic car. |

## Step 1: run the NLI model twice per row

```
e_ab = model says "entailment" for  premise = sent_a, hypothesis = sent_b
e_ba = model says "entailment" for  premise = sent_b, hypothesis = sent_a
```

Neutral and contradiction both count as "no entailment".

## Step 2: label the original instance (`<pair_id>__en-en__original`)

| e_ab | e_ba | label |
|---|---|---|
| yes | yes | `EQUIVALENCE` |
| yes | no | `FORWARD_ENTAILMENT` |
| no | yes | `BACKWARD_ENTAILMENT` |
| no | no | `NEGATIVE_OTHER` |

## Step 3: rows with a `rule_hint`

These pairs compare an entity with a prepositional phrase, for example "Pakistan" / "in Pakistan".
- **Annotation convention:** the annotators treat a PP as entailing its own object, which an NLI model would not reproduce. So the PP side was replaced by a sentence about its object. In the example row above, "in a classic car" became "There is a classic car."
- **Rule:** if the object sentence entails the entity sentence, the PP side entails the other side. Otherwise the label is `NEGATIVE_OTHER`.

| `rule_hint` | object sentence entails entity sentence | label |
|---|---|---|
| `PP_ENTAILS_OBJECT:a` | `e_ab` = yes | `FORWARD_ENTAILMENT` |
| `PP_ENTAILS_OBJECT:b` | `e_ba` = yes | `BACKWARD_ENTAILMENT` |
| either | no | `NEGATIVE_OTHER` |

## Step 4: label the flipped instance (`<pair_id>__en-en__flipped`)

- A flipped instance exists only for pairs that are not `NEGATIVE_OTHER` in the gold data. Check the official file for which ids exist.
- Its label is the reverse of the original's label: `FORWARD_ENTAILMENT` ↔ `BACKWARD_ENTAILMENT`, and `EQUIVALENCE` stays `EQUIVALENCE`.
- Because both directions come from the same two NLI calls, the predictions are always directionally consistent (SoftCons = 1.0).

## Step 5: score

- Write a CSV with the columns `instance_id,label`, one row per instance in the official submission template.
- Score it from the repository root:

```bash
python -m evaluation_functions --gold final_data/dev/dico_nli_dev_track1_reference.csv --predictions <your_predictions.csv> --output-dir scores/<name>
```

## Useful for analysis

- Break the scores down by `pair_type`, `domain`, and rows with and without `flags`.
- Optionally, choose an entailment probability threshold on **train**, for example `p(entailment) > 0.7` instead of the top label, and report dev with that threshold.
- Known weak spots:
  - headline PPs ("There is someone on Morsi supporters")
  - "of"/"about" PPs ("There is someone of the stop sign")
