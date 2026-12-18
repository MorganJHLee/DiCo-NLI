# English baselines

The classifiers live in `baselines/`. Each module exposes `predict(premise, hypothesis)`.
The combined classifier checks entailment in both directions. It can skip source tokens
and must match the entire target (in order through the composed stage). A match in both directions yields equivalence.
Use the optional `stage` argument of `baselines.combined.predict` to reproduce each run.

| Stage | Rule added | English dev predictions |
| --- | --- | --- |
| `original` | Case-insensitive word deletion and WordNet hypernym closure | `combined_dev.csv` |
| `synonyms` | Two terms can match in either direction when WordNet lists both spellings in one synset | `combined_synonyms_dev.csv` |
| `plurals` | A source noun, including an irregular plural, can match a target among its WordNet noun base forms | `combined_plurals_dev.csv` |
| `multiword` | Try contiguous WordNet expressions of two or three tokens on either side alongside single tokens | `combined_multiword_dev.csv` |
| `articles` | Remove *a*, *an*, and *the* before multiword matching in both directions | `combined_articles_dev.csv` |
| `progressive` | Compare aligned verb lemmas for equivalence, grouping adjacent *be* and *-ing* forms and guarding ambiguous nouns | `combined_progressive_dev.csv` |
| `counts` | Compare positive counts and match noun heads and modifiers. Bare counts and *at least* are lower bounds. *At most* reverses both comparisons, and *exactly* requires equal counts and equivalent noun phrases | `combined_counts_dev.csv` |
| `composed` | Match normalized verb spans using shared WordNet verb senses or directional hypernyms, alongside surface matching | `combined_composed_dev.csv` |
| `unordered` (default) | Allow composed spans to match in any order, with each source position used at most once | `combined_unordered_dev.csv` |

The combined stages conservatively require identical tokens when they detect a listed negation or quantifier whose scope they cannot analyze (e.g. *no* or *at most*). From the counts stage onward, a recognized count comparison runs before this scope check. Counted phrases must have compatible bounds. Two explicitly bounded quantities can also be compared when both omit the noun phrase. Verb groups and WordNet expressions require adjacent original tokens.

The standalone hypernym-substitution control checks every aligned position with equal phrase lengths. The original source-coverage control is available with `legacy=True`. Run these commands from the repository root to generate all
English dev predictions in `experiment_data/baselines/` and score the full combined baseline.

```bash
python generate_baseline_predictions_dev.py
python -m evaluation_functions --gold final_data/dev/dico_nli_dev_track1_reference.csv \
  --predictions experiment_data/baselines/combined_unordered_dev.csv --output-dir scores/combined_unordered_dev
```
