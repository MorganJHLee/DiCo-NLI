# DiCo-NLI progress report

English Track 1 development set · 660 phrase pairs evaluated in their given direction · 277 reversible pairs

The first combined baseline correctly labeled 276 of 660 instances. With all nine stages, it labels **386 correctly (58.5%)**, and weighted F1 rises from **0.405 to 0.590**. Removing articles produced the largest single gain after the initial combination, adding 54 correct labels. Equivalence remains the clearest gap: the final system finds only 28 of 174 equivalent instances.

## Rules and examples

The first two systems were evaluated independently. The combined baseline then brings deletion and hypernym matching into one ordered comparison. Each subsequent row adds one rule to the preceding system. 

| System or added rule | How it works |
| --- | --- |
| Word deletion | One phrase entails the other if deleting tokens from it yields the other phrase in the same word order. For example, “wet white dog” entails “white dog.” Identical token sequences are classified as equivalent. |
| Hypernym closure | For each source word absent from the target, the baseline follows WordNet’s hypernym links to check whether it can reach a sense of any target word. Every such source word must pass. If there are no unmatched source words, the token sequences must be identical for that direction to pass. |
| Combined baseline | This stage combines deletion and hypernym substitution. It matches every target token in order, allowing source tokens to be skipped or matched to a more general WordNet term. For example, “wet dog” entails “animal” by skipping “wet” and matching “dog” to “animal.” |
| Synonyms | Two words can now match in either direction when WordNet lists both spellings in the same synset. This allows “a photograph” and “a picture” to match as equivalent. |
| Noun plurals | A source word ending in *-s* can now match a target word that WordNet recognizes as one of its noun base forms. This rule allows “dogs” to entail “dog” in the plural-to-singular direction. |
| Multiword terms | The matcher can now treat two or three consecutive words as one term when WordNet lists the expression, such as “ice cream.” It considers both the expression and its individual words when looking for an ordered match. |
| Articles | The baseline removes “a,” “an,” and “the” from both phrases before matching, so “a dog” and “the dog” are classified as equivalent. If either phrase is empty after removal, it predicts `NEGATIVE_OTHER`. |
| Verb forms | Phrases can now be equivalent when corresponding verb forms share a WordNet base form, as in “ran away” and “run away.” The rule compares tokens position by position and guards against treating noun pairs such as “dogs” and “dog” as equivalent. |
| Progressives | A form of *be* immediately followed by a recognized *-ing* verb is treated as one unit during verb comparison. This allows “is running away” and “runs away” to match as equivalent. |
| Coordination | Two simple noun phrases joined by “and” can now appear in either order. The rule compares the two parts after removing their leading articles, so “a cat and a dog” is equivalent to “a dog and a cat.” |
| Counts | For matching noun phrases with a leading positive count, the rule treats the count as a lower bound. Thus “11 Afghan children” entails “two Afghan children,” and equal counts give equivalence. Modifiers must match, and a count of one allows a singular–plural head match. |

## Overall scores

Weighted F1 weights each label by its frequency in the reference. Macro F1 gives the four labels equal weight. Changes (Δ) compare consecutive cumulative stages using the displayed F1 scores and exact counts.

| System | Weighted F1 | Δ weighted F1 | Macro F1 | Accuracy | Correct / 660 | Δ correct |
| --- | --- | --- | --- | --- | --- | --- |
| Word deletion | 0.339 | — | 0.332 | 35.5% | 234 | — |
| Hypernym closure | 0.085 | — | 0.104 | 16.8% | 111 | — |
| Combined baseline | 0.405 | — | 0.391 | 41.8% | 276 | — |
| Synonyms | 0.432 | +0.027 | 0.417 | 43.2% | 285 | +9 |
| Noun plurals | 0.462 | +0.030 | 0.445 | 46.4% | 306 | +21 |
| Multiword terms | 0.479 | +0.017 | 0.461 | 47.3% | 312 | +6 |
| Articles | 0.554 | +0.075 | 0.532 | 55.5% | 366 | +54 |
| Verb forms | 0.559 | +0.005 | 0.537 | 55.8% | 368 | +2 |
| Progressives | 0.570 | +0.011 | 0.548 | 56.4% | 372 | +4 |
| Coordination | 0.575 | +0.005 | 0.553 | 56.7% | 374 | +2 |
| Counts | 0.590 | +0.015 | 0.567 | 58.5% | 386 | +12 |

## Directional consistency

The scorer checks 277 pairs that have a gold label in both directions. SoftCons counts predictions that reverse compatibly (forward ↔ backward or equivalent ↔ equivalent). HardCons requires both predictions to match their gold labels. Predicting negative / other in both directions counts as a failed reversal.

| System | SoftCons | HardCons | Both directions correct | Consistent but incorrect | Failed reversal |
| --- | --- | --- | --- | --- | --- |
| Word deletion | 0.256 | 0.235 | 65 | 6 | 206 |
| Hypernym closure | 0.087 | 0.029 | 8 | 16 | 253 |
| Combined baseline | 0.354 | 0.318 | 88 | 10 | 179 |
| Synonyms | 0.379 | 0.336 | 93 | 12 | 172 |
| Noun plurals | 0.419 | 0.375 | 104 | 12 | 161 |
| Multiword terms | 0.430 | 0.386 | 107 | 12 | 158 |
| Articles | 0.531 | 0.484 | 134 | 13 | 130 |
| Verb forms | 0.534 | 0.487 | 135 | 13 | 129 |
| Progressives | 0.538 | 0.495 | 137 | 12 | 128 |
| Coordination | 0.542 | 0.498 | 138 | 12 | 127 |
| Counts | 0.563 | 0.520 | 144 | 12 | 121 |

## Results by label

Precision is the share of predictions for a label that are correct. Recall is the share of gold instances of that label the system identifies. The scorer reports zero precision when a system never predicts a label.

| System | Forward precision | Forward recall | Backward precision | Backward recall | Equivalent precision | Equivalent recall | Negative / other precision | Negative / other recall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Word deletion | 0.903 | 0.342 | 0.903 | 0.342 | 0.000 | 0.000 | 0.202 | 0.981 |
| Hypernym closure | 0.258 | 0.042 | 0.286 | 0.042 | 0.000 | 0.000 | 0.158 | 0.896 |
| Combined baseline | 0.871 | 0.463 | 0.871 | 0.463 | 0.000 | 0.000 | 0.218 | 0.943 |
| Synonyms | 0.846 | 0.463 | 0.854 | 0.463 | 1.000 | 0.057 | 0.223 | 0.934 |
| Noun plurals | 0.861 | 0.521 | 0.861 | 0.521 | 1.000 | 0.057 | 0.233 | 0.925 |
| Multiword terms | 0.861 | 0.521 | 0.861 | 0.521 | 1.000 | 0.092 | 0.237 | 0.925 |
| Articles | 0.886 | 0.653 | 0.886 | 0.653 | 0.909 | 0.115 | 0.274 | 0.925 |
| Verb forms | 0.886 | 0.653 | 0.886 | 0.653 | 0.917 | 0.126 | 0.275 | 0.925 |
| Progressives | 0.892 | 0.653 | 0.892 | 0.653 | 0.929 | 0.149 | 0.277 | 0.925 |
| Coordination | 0.892 | 0.653 | 0.892 | 0.653 | 0.933 | 0.161 | 0.278 | 0.925 |
| Counts | 0.897 | 0.684 | 0.897 | 0.684 | 0.933 | 0.161 | 0.288 | 0.925 |

## Discussion

Currently, precision is good for forwards/backwards entailment and equivalence. 
Precision for negative/other is poor because the prediction function will predict negative/other whenever it is not able to find any other entailment relation. 
For the latest version of the system, this happens in 340/660 cases (52%).
Of the 340 negative/other predictions, only 98 are correct.
The other 240 account for 88% of all 274 classification errors.

Even after adding 9 cumulative combined stages, we achieve only 68% recall for forwards/backwards entailment, and only 16% recall for equivalence.
There are several 'stages' that only capture a handful of cases.
These are the 'multiword', 'verb forms', 'progressives' and 'coordination' stages (6, 2, 4, 2 resp.).
I could test how dropping stages would affect the overall scores.
Article removal accounted for 54 of the 110 additional correct predictions, it improved both precision and recall.
Interesting because it is one of the simplest stages.

Even though directional consistency scores look bad at the moment, this stems mainly from the fact that negaitve/other is massively overpredicted.
On all 121 failed reversals, the system predicted negative/other in both directions. On the other 156 pairs, every prediction reversed compatibly, and 144 pairs were correct in both directions
So once the recall issue is fixed, the softcons score should in fact be very high.

Im going to see if I can find some way to see if I can think of new stages that might improve recall.
If this does not work well enough, I will search for other 'rule-based' approaches that might perform better.