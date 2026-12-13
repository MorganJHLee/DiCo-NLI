# Task 4 — Sentence templates for DiCo-NLI

For the 11 December project meeting, test whether sentence-level NLI predicts the relation between two phrases.

1. Select 30 distinct phrase pairs, 20 with directional entailment and 10 with equivalence. Keep both directions of each pair.
2. Manually design sentence templates that preserve the meaning of the phrases.
3. Run a model from HW2 on both directions. Compare the predictions with the gold relations and report how many of the 60 directed examples are solved.

The [English development data](../final_data/dev/dico_nli_dev_track1_reference.csv) includes the gold labels and reverse-pair identifiers. The 30 selections are a convenience sample.

## Sentence pairs

[sentences.csv](sentences.csv) contains two sentences per phrase pair, one per row in the last column, `premise_sentence`. The two sentences use the same context and preserve the intended phrase relation. The script uses `reverse_pair_id` to look up the other sentence and tests both orderings.

## Reproduce the experiment

From the repository root, check the input and run the model in a Python environment with PyTorch, Transformers and NumPy.

    python3 task4/predict.py --check
    python task4/predict.py

The first prediction run needs access to the Hugging Face model unless it is already cached. The script uses the HW2 model `ynie/roberta-large-snli_mnli_fever_anli_R1_R2_R3-nli` as-is and the course helper from [assigntools](https://github.com/kovvalsky/assigntools/tree/9ca6a252bed457fae4422ff9ff1774802db283ac), included with its license under `hw2/`. The recorded run used Python 3.11.18, PyTorch 2.14.1, Transformers 5.23.0 and NumPy 2.4.6 on CPU, with cached model revision `5b605abab9b75bc87ab66cfc049ef58d9d64b8ed`.

## Results

| Metric | Correct | Accuracy |
|---|---:|---:|
| Entailment decision for each direction | 58/60 | 96.7% |
| Exact DiCo-NLI relation for each directed row | 56/60 | 93.3% |
| Exact DiCo-NLI relation per unique phrase pair | 28/30 | 93.3% |

The model returned 40 entailment, 19 neutral and 1 contradiction labels. A directional decision treats neutral and contradiction as absence of entailment. The exact relation uses both directions. Entailment in both gives equivalence, entailment in just one gives the corresponding one-way relation, and absence of entailment in both gives `NEGATIVE_OTHER`. One directional error can therefore make the exact relation wrong on both mirrored rows.

The model recovered 19 of 20 one-way relations and 9 of 10 equivalences. The [full predictions](predictions.csv) include both sentences, the raw HW2 label, the gold relation, and the two correctness flags.

| Phrase pair | What went wrong |
|---|---|
| `a black vehicle` / `a black car` | The model predicted entailment in both directions. A black car is a black vehicle, but a black vehicle could also be a van or a truck. |
| `a monochrome photograph` / `a black and white photo` | The model predicted contradiction from the monochrome sentence to the black-and-white sentence and entailment in the reverse direction. Both sentences specify a photo printed in shades of gray, so the gold relation is equivalence. |

These scores describe the selected English development examples and their particular sentence contexts.

## AI assistance

Chuangqi supplied Chinese sentences or scenarios for 23 phrase pairs. Codex translated or adapted those into English and drafted the examples for groups 5, 20, 23, 26, 27, 29 and 30 at Chuangqi's request. Codex also set up the table and scoring script, ran the model, and prepared this results summary.
