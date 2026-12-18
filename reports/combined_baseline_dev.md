# DiCo-NLI evaluation

Results from combined\_dev/scores.json

## Notes

This stage combines deletion and hypernym substitution. It matches every target token in order, allowing source tokens to be skipped or matched to a more general WordNet term. For example, “wet dog” entails “animal” by skipping “wet” and matching “dog” to “animal.”

Precision for backwards and forwards entailment seems pretty decent for a baseline. However, the prediction function never seems to classify anything as equivalent. Also the model has low recall for the forward/backwards (and equivalence) entailments, causing it to predict negative_other almost every time.

## Scores

| Metric | Score | Interpretation |
| --- | ---: | --- |
| Weighted F1 | 0.402 | Label F1 weighted by gold frequency |
| SoftCons | 0.350 | Compatible predictions on 97 of 277 reversible pairs |
| HardCons | 0.314 | Both directions correct on 87 of 277 reversible pairs |
| Macro F1 | 0.388 | Mean F1 across labels present in the reference |
| Accuracy | 41.5% | 274 of 660 instances labeled correctly |

## Directional consistency

| Pair outcome | Count | Share of reversible pairs |
| --- | ---: | ---: |
| Both directions correct | 87 | 31.4% |
| Consistent but incorrect | 10 | 3.6% |
| Failed reversal | 180 | 65.0% |
| **Total** | 277 | 100% |

## Results by label

Support counts gold instances. TP, FP and FN denote true positives, false positives and false negatives.

| Label | Support | Predicted | TP | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Forward | 190 | 100 | 87 | 13 | 103 | 0.870 | 0.458 | 0.600 |
| Backward | 190 | 100 | 87 | 13 | 103 | 0.870 | 0.458 | 0.600 |
| Equivalent | 174 | 0 | 0 | 0 | 174 | 0.000 | 0.000 | 0.000 |
| Negative / other | 106 | 460 | 100 | 360 | 6 | 0.217 | 0.943 | 0.353 |

## Confusion matrix

| Gold ↓ / Predicted → | Forward | Backward | Equivalent | Negative / other |
| --- | ---: | ---: | ---: | ---: |
| Forward | 87 | 2 | 0 | 101 |
| Backward | 2 | 87 | 0 | 101 |
| Equivalent | 8 | 8 | 0 | 158 |
| Negative / other | 3 | 3 | 0 | 100 |

## Pair errors

The scorer recorded details for **50 of 190** incorrectly classified pairs.

Phrase text comes from dico\_nli\_dev\_track1\_reference.csv.

**Pair 1** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000004__en-en__flipped` | anti-protest laws | anti-protest law | Forward | Negative / other |
| `dico_phrasis_0000004__en-en__original` | anti-protest law | anti-protest laws | Backward | Negative / other |

**Pair 2** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000008__en-en__flipped` | Iran nuclear experts and also world powers | World powers and Iran | Forward | Negative / other |
| `dico_phrasis_0000008__en-en__original` | World powers and Iran | Iran nuclear experts and also world powers | Backward | Negative / other |

**Pair 3** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000010__en-en__flipped` | Nine children | Five children | Forward | Negative / other |
| `dico_phrasis_0000010__en-en__original` | Five children | Nine children | Backward | Negative / other |

**Pair 4** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000018__en-en__flipped` | of all Rage rallies | march of anger | Forward | Negative / other |
| `dico_phrasis_0000018__en-en__original` | march of anger | of all Rage rallies | Backward | Negative / other |

**Pair 5** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000021__en-en__flipped` | Six killed | One dead | Forward | Negative / other |
| `dico_phrasis_0000021__en-en__original` | One dead | Six killed | Backward | Negative / other |

**Pair 6** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000024__en-en__flipped` | in destroying | destroy | Forward | Negative / other |
| `dico_phrasis_0000024__en-en__original` | destroy | in destroying | Backward | Negative / other |

**Pair 7** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000034__en-en__flipped` | Venezuela Government , Opposition Head | Venezuelan opposition leader | Forward | Negative / other |
| `dico_phrasis_0000034__en-en__original` | Venezuelan opposition leader | Venezuela Government , Opposition Head | Backward | Negative / other |

**Pair 8** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000059__en-en__flipped` | for costa concordia shipwreck disaster | over Costa Concordia disaster | Forward | Negative / other |
| `dico_phrasis_0000059__en-en__original` | over Costa Concordia disaster | for costa concordia shipwreck disaster | Backward | Negative / other |

**Pair 9** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000070__en-en__flipped` | for huge democracy rally | for democracy march | Forward | Negative / other |
| `dico_phrasis_0000070__en-en__original` | for democracy march | for huge democracy rally | Backward | Negative / other |

**Pair 10** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000078__en-en__flipped` | in Afghan city | in Afghanistan | Forward | Negative / other |
| `dico_phrasis_0000078__en-en__original` | in Afghanistan | in Afghan city | Backward | Negative / other |

**Pair 11** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000087__en-en__flipped` | as national security adviser | as his security adviser | Forward | Negative / other |
| `dico_phrasis_0000087__en-en__original` | as his security adviser | as national security adviser | Backward | Negative / other |

**Pair 12** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000099__en-en__flipped` | Three dogs | The dog | Forward | Negative / other |
| `dico_phrasis_0000099__en-en__original` | The dog | Three dogs | Backward | Negative / other |

**Pair 13** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000101__en-en__flipped` | A biker | A person | Forward | Negative / other |
| `dico_phrasis_0000101__en-en__original` | A person | A biker | Backward | Negative / other |

**Pair 14** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000118__en-en__flipped` | through the tall green grass | on the grass | Forward | Negative / other |
| `dico_phrasis_0000118__en-en__original` | on the grass | through the tall green grass | Backward | Negative / other |

**Pair 15** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000125__en-en__flipped` | in an overgrown green grassy field | through green grass | Forward | Negative / other |
| `dico_phrasis_0000125__en-en__original` | through green grass | in an overgrown green grassy field | Backward | Negative / other |

**Pair 16** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000133__en-en__flipped` | The German shepherd dark dog | A black dog | Forward | Negative / other |
| `dico_phrasis_0000133__en-en__original` | A black dog | The German shepherd dark dog | Backward | Negative / other |

**Pair 17** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000141__en-en__flipped` | in front of a pool | at a pool | Forward | Negative / other |
| `dico_phrasis_0000141__en-en__original` | at a pool | in front of a pool | Backward | Negative / other |

**Pair 18** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000162__en-en__flipped` | of every horse | a horse | Forward | Negative / other |
| `dico_phrasis_0000162__en-en__original` | a horse | of every horse | Backward | Negative / other |

**Pair 19** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000185__en-en__flipped` | Three girls | The girl | Forward | Negative / other |
| `dico_phrasis_0000185__en-en__original` | The girl | Three girls | Backward | Negative / other |

**Pair 20** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000190__en-en__flipped` | The brownish and white dogs | The tan and white dog | Forward | Negative / other |
| `dico_phrasis_0000190__en-en__original` | The tan and white dog | The brownish and white dogs | Backward | Negative / other |

**Pair 21** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000198__en-en__flipped` | a chocolate bar | a candy bar | Forward | Negative / other |
| `dico_phrasis_0000198__en-en__original` | a candy bar | a chocolate bar | Backward | Negative / other |

**Pair 22** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000219__en-en__flipped` | around the flat snowy street | across the snow | Forward | Negative / other |
| `dico_phrasis_0000219__en-en__original` | across the snow | around the flat snowy street | Backward | Negative / other |

**Pair 23** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000221__en-en__flipped` | in a grassy green field | in a yard | Forward | Negative / other |
| `dico_phrasis_0000221__en-en__original` | in a yard | in a grassy green field | Backward | Negative / other |

**Pair 24** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000223__en-en__flipped` | of a brown bull | while a bull | Forward | Negative / other |
| `dico_phrasis_0000223__en-en__original` | while a bull | of a brown bull | Backward | Negative / other |

**Pair 25** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000226__en-en__flipped` | through a green yard | through the grass | Forward | Negative / other |
| `dico_phrasis_0000226__en-en__original` | through the grass | through a green yard | Backward | Negative / other |

**Pair 26** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000249__en-en__flipped` | its first memorial | remembered | Forward | Negative / other |
| `dico_phrasis_0000249__en-en__original` | remembered | its first memorial | Backward | Negative / other |

**Pair 27** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000277__en-en__flipped` | stroke | health problem | Forward | Negative / other |
| `dico_phrasis_0000277__en-en__original` | health problem | stroke | Backward | Negative / other |

**Pair 28** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000279__en-en__flipped` | 11 Afghan children | two Afghan children | Forward | Negative / other |
| `dico_phrasis_0000279__en-en__original` | two Afghan children | 11 Afghan children | Backward | Negative / other |

**Pair 29** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000283__en-en__flipped` | Muslim Brotherhood supporters | Muslim Brotherhood supporter | Forward | Negative / other |
| `dico_phrasis_0000283__en-en__original` | Muslim Brotherhood supporter | Muslim Brotherhood supporters | Backward | Negative / other |

**Pair 30** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000303__en-en__flipped` | in prayer and song | prays | Forward | Negative / other |
| `dico_phrasis_0000303__en-en__original` | prays | in prayer and song | Backward | Negative / other |

**Pair 31** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000328__en-en__flipped` | in NW Pakistan | in Pak | Forward | Negative / other |
| `dico_phrasis_0000328__en-en__original` | in Pak | in NW Pakistan | Backward | Negative / other |

**Pair 32** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000329__en-en__flipped` | Suicide bombers | Suicide bomber | Forward | Negative / other |
| `dico_phrasis_0000329__en-en__original` | Suicide bomber | Suicide bombers | Backward | Negative / other |

**Pair 33** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000345__en-en__flipped` | after Zimmerman | George Zimmerman | Forward | Negative / other |
| `dico_phrasis_0000345__en-en__original` | George Zimmerman | after Zimmerman | Backward | Negative / other |

**Pair 34** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000350__en-en__flipped` | of all people | 8-10 people | Forward | Negative / other |
| `dico_phrasis_0000350__en-en__original` | 8-10 people | of all people | Backward | Negative / other |

**Pair 35** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000370__en-en__flipped` | on Syria military action | over Syria action | Forward | Negative / other |
| `dico_phrasis_0000370__en-en__original` | over Syria action | on Syria military action | Backward | Negative / other |

**Pair 36** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000405__en-en__flipped` | at Morsi rallies | at Morsi rally | Forward | Negative / other |
| `dico_phrasis_0000405__en-en__original` | at Morsi rally | at Morsi rallies | Backward | Negative / other |

**Pair 37** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000432__en-en__flipped` | with a black top and a necklace | with a big necklace | Forward | Negative / other |
| `dico_phrasis_0000432__en-en__original` | with a big necklace | with a black top and a necklace | Backward | Negative / other |

**Pair 38** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000444__en-en__flipped` | in a lush green field | in the field | Forward | Negative / other |
| `dico_phrasis_0000444__en-en__original` | in the field | in a lush green field | Backward | Negative / other |

**Pair 39** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000447__en-en__flipped` | four people | Two people | Forward | Negative / other |
| `dico_phrasis_0000447__en-en__original` | Two people | four people | Backward | Negative / other |

**Pair 40** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000452__en-en__flipped` | A small orange and white dog | A brownish and white dog | Forward | Negative / other |
| `dico_phrasis_0000452__en-en__original` | A brownish and white dog | A small orange and white dog | Backward | Negative / other |

**Pair 41** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000487__en-en__flipped` | on branches | on the branch | Forward | Negative / other |
| `dico_phrasis_0000487__en-en__original` | on the branch | on branches | Backward | Negative / other |

**Pair 42** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000493__en-en__flipped` | on the brown horse | a horse | Forward | Negative / other |
| `dico_phrasis_0000493__en-en__original` | a horse | on the brown horse | Backward | Negative / other |

**Pair 43** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000497__en-en__flipped` | of some runway | from the airport | Forward | Negative / other |
| `dico_phrasis_0000497__en-en__original` | from the airport | of some runway | Backward | Negative / other |

**Pair 44** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000499__en-en__flipped` | inside a cow-schemed , fur-covered dome | inside and black and white furry enclosure | Forward | Negative / other |
| `dico_phrasis_0000499__en-en__original` | inside and black and white furry enclosure | inside a cow-schemed , fur-covered dome | Backward | Negative / other |

**Pair 45** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000514__en-en__flipped` | from a bird feeder | from the feeder | Forward | Negative / other |
| `dico_phrasis_0000514__en-en__original` | from the feeder | from a bird feeder | Backward | Negative / other |

**Pair 46** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000541__en-en__flipped` | along the street | a street | Forward | Negative / other |
| `dico_phrasis_0000541__en-en__original` | a street | along the street | Backward | Negative / other |

**Pair 47** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000552__en-en__flipped` | Dining room with wooden dining table | The dining room table | Forward | Negative / other |
| `dico_phrasis_0000552__en-en__original` | The dining room table | Dining room with wooden dining table | Backward | Negative / other |

**Pair 48** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000562__en-en__flipped` | at a window | the window | Forward | Negative / other |
| `dico_phrasis_0000562__en-en__original` | the window | at a window | Backward | Negative / other |

**Pair 49** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000568__en-en__flipped` | A red and white double decker bus is parked | Parked white double decker bus | Forward | Negative / other |
| `dico_phrasis_0000568__en-en__original` | Parked white double decker bus | A red and white double decker bus is parked | Backward | Negative / other |

**Pair 50** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000602__en-en__flipped` | A gray , black , and white cat | The black and white cat | Forward | Negative / other |
| `dico_phrasis_0000602__en-en__original` | The black and white cat | A gray , black , and white cat | Backward | Negative / other |
