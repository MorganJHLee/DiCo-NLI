# DiCo-NLI progress report

English Track 1 development set · 660 phrase pairs evaluated in their given direction · 277 reversible pairs

## Discussion

The current final baseline correctly labels **391 of 660 instances (59.2%)**, up from 274 for the first combined baseline. That is a net gain of **117 correct predictions**. Weighted F1 rises from **0.402 to 0.595**.

Forward precision is 86.2% and backwards precision is 86.8%. Both have reached a recall of 68.9%. I think this is quite decent for a rule-based baseline.

Equivalence remains a big issue. its precision is high (94.1%) but its recall has remained very low (18.4%).

Whenever the system is not able to find an entailment relation, it falls back on predicting negative/other. As such, the final baseline predicts `NEGATIVE_OTHER` on 323 instances (48.9%). Only 97 of those predictions are correct. The other 226 account for 84% of its 269 classification errors.

Across the 277 reversible pairs, all 113 failed reversals received `NEGATIVE_OTHER` in both directions. The remaining 164 pairs reversed consistently, of which 17 were incorrect.

The most succesful stage/change was the removal of articles (the, a, an), it resulted in 52 additional correct predictions. Many other stages (4,6,8,9) were only able to produce 5 or 6 additional correct predictions.

During the meeting I want to discuss if the baselines needs to be improved further. If we want to improve the baselines performance, I can try to further increase recall (specifically equivalence).

I could even "cheat" and make the model predict equivalence (instead of negative) whenever no entailment relation is found, as there remain more uncaptured equivalencies in the dataset than the total number of negative instances. This would increase the total accuracy and f1, and cause a slight decrease in weighted f1.

## How the baseline develops

### How the latest baseline works

These are the steps for one prediction with the final baseline (stage 9, `unordered`). A step that returns a label ends the prediction.

1. **Tokenize the phrases.** `predict()` case-folds the premise and hypothesis and splits each into tokens. Both token sequences still include their articles.

2. **Compare counts when both phrases have one.** `count_prediction()` looks for a leading positive count on each side and compares both the quantities and what is being counted. Bare counts and *at least* are lower bounds. For example, *11 Afghan children* entails *two children* because 11 ≥ 2 and Afghan children are children. For *at most*, both comparisons reverse. Thus *at most two children* entails *at most 11 Afghan children*. Two *exactly* phrases are equivalent only when their counts agree and their noun phrases match in both directions. If both counts are recognized, this step returns a label, including `NEGATIVE_OTHER` for different bound types. If either count cannot be parsed, continue to step 3.

3. **Check for remaining scope cues.** `requires_scope_analysis()` checks for words such as *no*, *every*, or *at most*. If it finds one, identical token sequences receive `EQUIVALENCE` and all other pairs receive `NEGATIVE_OTHER`. This prevents *dogs* from matching *no dogs* by deleting *no* at a later step.

4. **Remove articles during matching.** The verb and span matchers skip *a*, *an*, and *the*. If either phrase is empty after skipping them, return `NEGATIVE_OTHER`. We keep track of original token positions so that multiword expression are correctly generated.

5. **Check whole-phrase verb equivalence.** `same_verb_phrase()` groups an adjacent form of *be* and a recognized *-ing* verb into one unit, then compares the two sequences position by position. In *is running away* and *runs away*, the verb units share the WordNet base form *run* and the remaining word *away* matches. This gives `EQUIVALENCE`.

6. **Build candidate spans for both phrases.** At each position, `lexical_spans()` records the individual word and any two- or three-word expression that WordNet recognizes at that position. For *ice cream*, it keeps both the individual words and the expression *ice_cream*. Eligible verb forms, progressives, and infinitives can also contribute a span represented by its possible WordNet verb senses.

7. **Check coverage in both directions.** `covers_target_unordered(source, target)` finds candidate source matches for each target span. Words can match by identity, synonymy, directional hypernymy, or a plural-to-singular noun match. Verb-sense spans can match through a shared sense or a directional hypernym. Coverage succeeds if it reaches the end of the target using each source position at most once. Source spans may come from anywhere in the phrase, and extra source words may be skipped. This lets *small wet dog* cover *wet small dog*. In *tall man and a woman*, the single occurrence of *tall* can cover only one of the two occurrences in *tall man and tall woman*.

8. **Assign the relation label.** `relation_label()` combines the two coverage results. If the premise covers the hypothesis only, return `FORWARD_ENTAILMENT`. If the hypothesis covers the premise only, return `BACKWARD_ENTAILMENT`. Coverage in both directions gives `EQUIVALENCE`. If neither direction succeeds, return `NEGATIVE_OTHER`.

### Cumulative stages

The table below describes how each stage in the combined baseline differs from the stages that precede it.

| Stage | What changes | Example and effect |
| --- | --- | --- |
| 1. Combined baseline | Combines deletion and hypernym substitution in a single ordered match. Every target word must be covered, but the source can contain extra words. | *wet dog* → *animal* is forward entailment. Skip *wet* and match *dog* to *animal*. |
| 2. Synonyms | Adds a match in both directions when WordNet lists two spellings in the same synset. | *sofa* and *couch* change from negative/other to equivalent. |
| 3. Noun plurals | Adds a directional match from a plural noun to its WordNet base form, including irregular plurals. | *dogs* → *dog* changes from negative/other to forward entailment. |
| 4. Multiword terms | Lets either side match two or three adjacent words as one WordNet expression. Individual words remain available as alternative matches. | *red ice cream* → *frozen dessert* becomes forward entailment by matching *ice cream* to *frozen dessert* as whole expressions. |
| 5. Articles | Ignores *a*, *an*, and *the* on both sides before matching. An empty phrase after removal yields negative/other. | *a dog* and *the dog* become equivalent. |
| 6. Progressives | Adds a whole-phrase equivalence check. It compares aligned verb lemmas and groups an adjacent form of *be* with an *-ing* verb. | *is running away* → *runs away* changes from forward entailment to equivalence. |
| 7. Counts | Compares quantities as well as the nouns they count. Bare counts and *at least* use lower bounds. *At most* reverses both the numeric and noun comparisons. *Exactly* requires equal counts and equivalent noun phrases. | *11 Afghan children* → *two children* becomes forward entailment because 11 ≥ 2 and Afghan children are children. |
| 8. Composed | Makes verb senses available inside the ordinary span matcher. A verb match can now use a shared sense or a hypernym and combine with deletion elsewhere in the phrase. | *in destroying* → *destroy* becomes forward entailment. Skip *in* and match the verb senses of *destroying* and *destroy*. |
| 9. Unordered | Relaxes source word order. Each target span may match anywhere in the source, with each source position used at most once. | *small wet dog* and *wet small dog* become equivalent because both modifiers can be matched in either order. |

## Overall scores

Weighted F1 weights each label by its frequency in the reference. Macro F1 gives the four labels equal weight. Changes (Δ) compare each stage to its parent using the displayed F1 scores and exact counts.

![Weighted F1 rises from 0.402 to 0.595 across the nine combined stages.](figures/overall_scores.png)

| System | Weighted F1 | Δ weighted F1 | Macro F1 | Accuracy | Correct / 660 | Δ correct |
| --- | --- | --- | --- | --- | --- | --- |
| Word deletion | 0.339 | — | 0.332 | 35.5% | 234 | — |
| Hypernym closure | 0.085 | — | 0.104 | 16.8% | 111 | — |
| Hypernym substitution | 0.079 | — | 0.099 | 17.4% | 115 | — |
| 1. Combined baseline | 0.402 | — | 0.388 | 41.5% | 274 | — |
| 2. Synonyms | 0.429 | +0.027 | 0.414 | 42.9% | 283 | +9 |
| 3. Noun plurals | 0.459 | +0.030 | 0.442 | 46.1% | 304 | +21 |
| 4. Multiword terms | 0.476 | +0.017 | 0.458 | 47.0% | 310 | +6 |
| 5. Articles | 0.549 | +0.073 | 0.528 | 54.8% | 362 | +52 |
| 6. Progressives | 0.565 | +0.016 | 0.543 | 55.8% | 368 | +6 |
| 7. Counts | 0.580 | +0.015 | 0.557 | 57.6% | 380 | +12 |
| 8. Composed | 0.589 | +0.009 | 0.566 | 58.3% | 385 | +5 |
| 9. Unordered | 0.595 | +0.006 | 0.574 | 59.2% | 391 | +6 |

## Directional consistency

The scorer checks 277 pairs that have a gold label in both directions. SoftCons counts predictions that reverse compatibly (forward ↔ backward or equivalent ↔ equivalent). HardCons requires both predictions to match their gold labels. Predicting negative / other in both directions counts as a failed reversal.

![Both directions are correct on 147 of 277 reversible pairs at stage 9.](figures/directional_consistency.png)

| System | SoftCons | HardCons | Both directions correct | Consistent but incorrect | Failed reversal |
| --- | --- | --- | --- | --- | --- |
| Word deletion | 0.256 | 0.235 | 65 | 6 | 206 |
| Hypernym closure | 0.087 | 0.029 | 8 | 16 | 253 |
| Hypernym substitution | 0.025 | 0.022 | 6 | 1 | 270 |
| 1. Combined baseline | 0.350 | 0.314 | 87 | 10 | 180 |
| 2. Synonyms | 0.375 | 0.332 | 92 | 12 | 173 |
| 3. Noun plurals | 0.415 | 0.372 | 103 | 12 | 162 |
| 4. Multiword terms | 0.426 | 0.383 | 106 | 12 | 159 |
| 5. Articles | 0.523 | 0.477 | 132 | 13 | 132 |
| 6. Progressives | 0.531 | 0.487 | 135 | 12 | 130 |
| 7. Counts | 0.552 | 0.509 | 141 | 12 | 124 |
| 8. Composed | 0.570 | 0.520 | 144 | 14 | 119 |
| 9. Unordered | 0.592 | 0.531 | 147 | 17 | 113 |

## Results by label

Precision is the share of predictions for a label that are correct. Recall is the share of gold instances of that label the system identifies. The scorer reports zero precision when a system never predicts a label.

![Final equivalence precision reaches 94.1% and recall reaches 18.4%.](figures/label_precision_recall.png)

| System | Forward precision | Forward recall | Backward precision | Backward recall | Equivalent precision | Equivalent recall | Negative / other precision | Negative / other recall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Word deletion | 0.903 | 0.342 | 0.903 | 0.342 | 0.000 | 0.000 | 0.202 | 0.981 |
| Hypernym closure | 0.258 | 0.042 | 0.286 | 0.042 | 0.000 | 0.000 | 0.158 | 0.896 |
| Hypernym substitution | 0.750 | 0.032 | 0.667 | 0.032 | 0.000 | 0.000 | 0.160 | 0.972 |
| 1. Combined baseline | 0.870 | 0.458 | 0.870 | 0.458 | 0.000 | 0.000 | 0.217 | 0.943 |
| 2. Synonyms | 0.845 | 0.458 | 0.853 | 0.458 | 1.000 | 0.057 | 0.222 | 0.934 |
| 3. Noun plurals | 0.860 | 0.516 | 0.860 | 0.516 | 1.000 | 0.057 | 0.232 | 0.925 |
| 4. Multiword terms | 0.860 | 0.516 | 0.860 | 0.516 | 1.000 | 0.092 | 0.236 | 0.925 |
| 5. Articles | 0.884 | 0.642 | 0.884 | 0.642 | 0.909 | 0.115 | 0.271 | 0.925 |
| 6. Progressives | 0.891 | 0.642 | 0.891 | 0.642 | 0.929 | 0.149 | 0.274 | 0.925 |
| 7. Counts | 0.895 | 0.674 | 0.895 | 0.674 | 0.929 | 0.149 | 0.283 | 0.925 |
| 8. Composed | 0.878 | 0.679 | 0.884 | 0.679 | 0.938 | 0.172 | 0.290 | 0.915 |
| 9. Unordered | 0.862 | 0.689 | 0.868 | 0.689 | 0.941 | 0.184 | 0.300 | 0.915 |
