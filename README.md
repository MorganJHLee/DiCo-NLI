# DiCo-NLI

## English baselines

The classifiers live in `baselines/`. Each module exposes `predict(premise, hypothesis)`.
The combined classifier checks entailment in both directions. It can skip source tokens
and must match the entire target in order. A match in both directions yields equivalence.
Use the optional `stage` argument of `baselines.combined.predict` to reproduce each run.

| Stage | Rule added | English dev predictions |
| --- | --- | --- |
| `original` | Case-insensitive word deletion and WordNet hypernym closure | `combined_dev.csv` |
| `synonyms` | Two terms can match in either direction when WordNet lists both spellings in one synset | `combined_synonyms_dev.csv` |
| `plurals` | A source noun ending in *s* can match a target among its WordNet noun base forms | `combined_plurals_dev.csv` |
| `multiword` | Try contiguous WordNet expressions of two or three tokens on either side alongside single tokens | `combined_multiword_dev.csv` |
| `articles` | Remove *a*, *an*, and *the* before multiword matching in both directions | `combined_articles_dev.csv` |
| `verbs` | Recognize equivalence when aligned words are identical or share a WordNet verb lemma, with a guard for ambiguous nouns | `combined_verbs_dev.csv` |
| `progressive` (default) | Also group an adjacent form of *be* and a WordNet *-ing* verb for the equivalence check | `combined_progressive_dev.csv` |
| `coordination` | Recognize two simple noun phrases joined by *and* in reversed order, ignoring leading articles and preserving modifiers | `combined_coordination_dev.csv` |
| `counts` | Read a leading positive count as a lower bound on the same noun phrase. Accept digits and English cardinals through ninety-nine | `combined_counts_dev.csv` |

The stages are cumulative. Run these commands from the repository root to generate all
English dev predictions in `experiment_data/baselines/` and score the full combined baseline.

```bash
python generate_baseline_predictions_dev.py
python -m evaluation_functions --gold final_data/dev/dico_nli_dev_track1_reference.csv \
  --predictions experiment_data/baselines/combined_counts_dev.csv --output-dir scores/combined_counts_dev
```
