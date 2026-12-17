# Task 2: sentence-level NLI on English Track 1 dev

## Setup

I used Junhao's generated [development sentences](../template_generate/output/sentences_dev_track1.csv) from `ebf53a1` and the RoBERTa model from Task 4. Each of the 383 phrase pairs gives two model inputs, `sent_a` as premise and then `sent_b` as premise. The 766 model predictions are shared by both runs below. The official submission template has 660 rows, including the flipped instances for 277 pairs.

- **Model only.** Combine the two entailment decisions into one DiCo-NLI label.
- **Model + PP rule.** For the 43 entity/prepositional-phrase pairs with a `rule_hint`, keep only the direction from the PP side to the entity side. For the other pairs, use the same label as the first run.

The model uses its highest-scoring label in each direction. Neutral and contradiction both count as no entailment for this mapping. The model was run on CPU with cached revision `5b605abab9b75bc87ab66cfc049ef58d9d64b8ed`, Python 3.11.18, PyTorch 2.14.1 and Transformers 5.23.0.

## Official scores

| Run | Weighted F1 | Accuracy | SoftCons | HardCons |
|---|---:|---:|---:|---:|
| Model only | 0.6695 | 440/660 (66.67%) | 251/277 (0.9061) | 193/277 (0.6968) |
| Model + PP rule | 0.7141 | 469/660 (71.06%) | 247/277 (0.8917) | 205/277 (0.7401) |

The PP rule fixes 18 original pairs, makes one previously correct pair wrong, and changes five other wrong answers. On the 43 pairs with a hint, original-order accuracy goes from 17/43 to 34/43. There are four fewer compatible reversals overall, even though twelve more reciprocal pairs have both labels correct. For example, the scorer counts `NEGATIVE_OTHER` in both directions as a SoftCons failure on a pair with a gold reverse instance.

| Original-order group | Count | Model only correct | Model + PP rule correct |
|---|---:|---:|---:|
| E-E | 163 | 116 | 116 |
| PP-PP | 118 | 76 | 76 |
| E-PP | 43 | 17 | 34 |
| M-M | 32 | 20 | 20 |
| M-PP | 15 | 11 | 11 |
| Other types | 12 | 7 | 7 |
| All original instances | 383 | 247 | 264 |

Of the 50 pairs with a generation flag, 30 are correct with the model alone and 34 with the rule. Of the 333 pairs without a flag, 217 and 230 are correct, respectively.

## Examples for Friday

| A / B | What the run showed |
|---|---|
| `Thursday` / `on Thursday` (`0000284`) | The generator produces `There is Thursday.` twice. The model predicts equivalence. The PP rule keeps B→A, matching the reference. |
| `of a television screen` / `The wall-mounted flat-screen TV` (`0000616`) | The model predicts B→A, matching the reference. The PP hint permits only A→B, which the model calls neutral, so the rule changes the answer to `NEGATIVE_OTHER`. |
| `a black vehicle` / `a black car` (`0000449`) | The model still predicts entailment in both directions with the new sentences. A vehicle could be a truck, so only B→A is valid. |
| `an adult female` / `a woman` (`0000729`) | Task 4's restaurant sentences were both classified as entailment. With `There is an adult female.` and `There is a woman.`, the model predicts entailment A→B and neutral B→A, against the equivalence reference. |

The same 30 phrase pairs from Task 4 get 28/30 with the recorded manual sentences and 27/30 with the generated sentences, for either run above. This overlap is a small comparison of sentence choices. The two official score rows above use the full development set.

## Reproduce

From the repository root in an environment with PyTorch, Transformers and NumPy:

```bash
python generate_template_predictions_dev.py
python -m evaluation_functions --gold final_data/dev/dico_nli_dev_track1_reference.csv \
  --predictions experiment_data/template_nli/dev_model_only.csv --output-dir scores/template_nli_dev/model_only
python -m evaluation_functions --gold final_data/dev/dico_nli_dev_track1_reference.csv \
  --predictions experiment_data/template_nli/dev_pp_rule.csv --output-dir scores/template_nli_dev/pp_rule
```

The [diagnostic CSV](../experiment_data/template_nli/dev_diagnostics.csv) includes both input sentences, the raw directed NLI labels and both mapped labels. Codex helped connect the existing model, run and verify the experiment, and draft this report.
