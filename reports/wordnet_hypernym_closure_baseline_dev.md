# WordNet hypernym closure baseline on the English development set

Results from hypernym\_closure\_dev/scores.json

## Notes

For each source word absent from the target, the baseline follows WordNet’s hypernym links to check whether it can reach a sense of any target word. Every such source word must pass. If there are no unmatched source words, the token sequences must be identical for that direction to pass.

## Scores

| Metric | Score | Interpretation |
| --- | ---: | --- |
| Weighted F1 | 0.085 | Label F1 weighted by gold frequency |
| SoftCons | 0.087 | Compatible predictions on 24 of 277 reversible pairs |
| HardCons | 0.029 | Both directions correct on 8 of 277 reversible pairs |
| Macro F1 | 0.104 | Mean F1 across labels present in the reference |
| Accuracy | 16.8% | 111 of 660 instances labeled correctly |

## Directional consistency

| Pair outcome | Count | Share of reversible pairs |
| --- | ---: | ---: |
| Both directions correct | 8 | 2.9% |
| Consistent but incorrect | 16 | 5.8% |
| Failed reversal | 253 | 91.3% |
| **Total** | 277 | 100% |

## Results by label

Support counts gold instances. TP, FP and FN denote true positives, false positives and false negatives.

| Label | Support | Predicted | TP | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Forward | 190 | 31 | 8 | 23 | 182 | 0.258 | 0.042 | 0.072 |
| Backward | 190 | 28 | 8 | 20 | 182 | 0.286 | 0.042 | 0.073 |
| Equivalent | 174 | 0 | 0 | 0 | 174 | 0.000 | 0.000 | 0.000 |
| Negative / other | 106 | 601 | 95 | 506 | 11 | 0.158 | 0.896 | 0.269 |

## Confusion matrix

| Gold ↓ / Predicted → | Forward | Backward | Equivalent | Negative / other |
| --- | ---: | ---: | ---: | ---: |
| Forward | 8 | 2 | 0 | 180 |
| Backward | 2 | 8 | 0 | 180 |
| Equivalent | 14 | 14 | 0 | 146 |
| Negative / other | 7 | 4 | 0 | 95 |

## Pair errors

The scorer recorded details for **50 of 269** incorrectly classified pairs.

Phrase text comes from dico\_nli\_dev\_track1\_reference.csv.

**Pair 1** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000002__en-en__flipped` | 's war shrine visit | 's shrine visit | Forward | Negative / other |
| `dico_phrasis_0000002__en-en__original` | 's shrine visit | 's war shrine visit | Backward | Negative / other |

**Pair 2** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000004__en-en__flipped` | anti-protest laws | anti-protest law | Forward | Negative / other |
| `dico_phrasis_0000004__en-en__original` | anti-protest law | anti-protest laws | Backward | Negative / other |

**Pair 3** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000008__en-en__flipped` | Iran nuclear experts and also world powers | World powers and Iran | Forward | Negative / other |
| `dico_phrasis_0000008__en-en__original` | World powers and Iran | Iran nuclear experts and also world powers | Backward | Negative / other |

**Pair 4** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000010__en-en__flipped` | Nine children | Five children | Forward | Negative / other |
| `dico_phrasis_0000010__en-en__original` | Five children | Nine children | Backward | Negative / other |

**Pair 5** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000018__en-en__flipped` | of all Rage rallies | march of anger | Forward | Negative / other |
| `dico_phrasis_0000018__en-en__original` | march of anger | of all Rage rallies | Backward | Negative / other |

**Pair 6** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000019__en-en__flipped` | Security video | Video | Forward | Negative / other |
| `dico_phrasis_0000019__en-en__original` | Video | Security video | Backward | Negative / other |

**Pair 7** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000021__en-en__flipped` | Six killed | One dead | Forward | Negative / other |
| `dico_phrasis_0000021__en-en__original` | One dead | Six killed | Backward | Negative / other |

**Pair 8** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000023__en-en__flipped` | Pope Francis | pope | Forward | Negative / other |
| `dico_phrasis_0000023__en-en__original` | pope | Pope Francis | Backward | Negative / other |

**Pair 9** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000024__en-en__flipped` | in destroying | destroy | Forward | Negative / other |
| `dico_phrasis_0000024__en-en__original` | destroy | in destroying | Backward | Negative / other |

**Pair 10** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000030__en-en__flipped` | Wikileaks soldier Bradley Manning | Bradley Manning | Forward | Negative / other |
| `dico_phrasis_0000030__en-en__original` | Bradley Manning | Wikileaks soldier Bradley Manning | Backward | Negative / other |

**Pair 11** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000031__en-en__flipped` | Brazil crowds | Brazil | Forward | Negative / other |
| `dico_phrasis_0000031__en-en__original` | Brazil | Brazil crowds | Backward | Negative / other |

**Pair 12** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000034__en-en__flipped` | Venezuela Government , Opposition Head | Venezuelan opposition leader | Forward | Negative / other |
| `dico_phrasis_0000034__en-en__original` | Venezuelan opposition leader | Venezuela Government , Opposition Head | Backward | Negative / other |

**Pair 13** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000046__en-en__flipped` | as new CEO | as CEO | Forward | Negative / other |
| `dico_phrasis_0000046__en-en__original` | as CEO | as new CEO | Backward | Negative / other |

**Pair 14** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000059__en-en__flipped` | for costa concordia shipwreck disaster | over Costa Concordia disaster | Forward | Negative / other |
| `dico_phrasis_0000059__en-en__original` | over Costa Concordia disaster | for costa concordia shipwreck disaster | Backward | Negative / other |

**Pair 15** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000070__en-en__flipped` | for huge democracy rally | for democracy march | Forward | Negative / other |
| `dico_phrasis_0000070__en-en__original` | for democracy march | for huge democracy rally | Backward | Negative / other |

**Pair 16** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000078__en-en__flipped` | in Afghan city | in Afghanistan | Forward | Negative / other |
| `dico_phrasis_0000078__en-en__original` | in Afghanistan | in Afghan city | Backward | Negative / other |

**Pair 17** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000087__en-en__flipped` | as national security adviser | as his security adviser | Forward | Negative / other |
| `dico_phrasis_0000087__en-en__original` | as his security adviser | as national security adviser | Backward | Negative / other |

**Pair 18** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000096__en-en__flipped` | A man and a woman | A man | Forward | Negative / other |
| `dico_phrasis_0000096__en-en__original` | A man | A man and a woman | Backward | Negative / other |

**Pair 19** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000099__en-en__flipped` | Three dogs | The dog | Forward | Negative / other |
| `dico_phrasis_0000099__en-en__original` | The dog | Three dogs | Backward | Negative / other |

**Pair 20** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000101__en-en__flipped` | A biker | A person | Forward | Negative / other |
| `dico_phrasis_0000101__en-en__original` | A person | A biker | Backward | Negative / other |

**Pair 21** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000106__en-en__flipped` | with a tennis ball | with a ball | Forward | Negative / other |
| `dico_phrasis_0000106__en-en__original` | with a ball | with a tennis ball | Backward | Negative / other |

**Pair 22** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000118__en-en__flipped` | through the tall green grass | on the grass | Forward | Negative / other |
| `dico_phrasis_0000118__en-en__original` | on the grass | through the tall green grass | Backward | Negative / other |

**Pair 23** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000120__en-en__flipped` | A white boat | a boat | Forward | Negative / other |
| `dico_phrasis_0000120__en-en__original` | a boat | A white boat | Backward | Negative / other |

**Pair 24** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000125__en-en__flipped` | in an overgrown green grassy field | through green grass | Forward | Negative / other |
| `dico_phrasis_0000125__en-en__original` | through green grass | in an overgrown green grassy field | Backward | Negative / other |

**Pair 25** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000133__en-en__flipped` | The German shepherd dark dog | A black dog | Forward | Negative / other |
| `dico_phrasis_0000133__en-en__original` | A black dog | The German shepherd dark dog | Backward | Negative / other |

**Pair 26** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000141__en-en__flipped` | in front of a pool | at a pool | Forward | Negative / other |
| `dico_phrasis_0000141__en-en__original` | at a pool | in front of a pool | Backward | Negative / other |

**Pair 27** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000145__en-en__flipped` | Two brown dogs | Two dogs | Forward | Negative / other |
| `dico_phrasis_0000145__en-en__original` | Two dogs | Two brown dogs | Backward | Negative / other |

**Pair 28** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000162__en-en__flipped` | of every horse | a horse | Forward | Negative / other |
| `dico_phrasis_0000162__en-en__original` | a horse | of every horse | Backward | Negative / other |

**Pair 29** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000164__en-en__flipped` | A young man | A man | Forward | Negative / other |
| `dico_phrasis_0000164__en-en__original` | A man | A young man | Backward | Negative / other |

**Pair 30** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000165__en-en__flipped` | A black pit bull dog | A black dog | Forward | Negative / other |
| `dico_phrasis_0000165__en-en__original` | A black dog | A black pit bull dog | Backward | Negative / other |

**Pair 31** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000185__en-en__flipped` | Three girls | The girl | Forward | Negative / other |
| `dico_phrasis_0000185__en-en__original` | The girl | Three girls | Backward | Negative / other |

**Pair 32** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000190__en-en__flipped` | The brownish and white dogs | The tan and white dog | Forward | Negative / other |
| `dico_phrasis_0000190__en-en__original` | The tan and white dog | The brownish and white dogs | Backward | Negative / other |

**Pair 33** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000192__en-en__flipped` | a blond girl | A woman | Forward | Negative / other |
| `dico_phrasis_0000192__en-en__original` | A woman | a blond girl | Backward | Negative / other |

**Pair 34** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000198__en-en__flipped` | a chocolate bar | a candy bar | Forward | Negative / other |
| `dico_phrasis_0000198__en-en__original` | a candy bar | a chocolate bar | Backward | Negative / other |

**Pair 35** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000219__en-en__flipped` | around the flat snowy street | across the snow | Forward | Negative / other |
| `dico_phrasis_0000219__en-en__original` | across the snow | around the flat snowy street | Backward | Negative / other |

**Pair 36** · SoftCons 1 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000221__en-en__flipped` | in a grassy green field | in a yard | Forward | Backward |
| `dico_phrasis_0000221__en-en__original` | in a yard | in a grassy green field | Backward | Forward |

**Pair 37** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000223__en-en__flipped` | of a brown bull | while a bull | Forward | Negative / other |
| `dico_phrasis_0000223__en-en__original` | while a bull | of a brown bull | Backward | Negative / other |

**Pair 38** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000226__en-en__flipped` | through a green yard | through the grass | Forward | Negative / other |
| `dico_phrasis_0000226__en-en__original` | through the grass | through a green yard | Backward | Negative / other |

**Pair 39** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000240__en-en__flipped` | Cambodia opposition leaders | Opposition leaders | Forward | Negative / other |
| `dico_phrasis_0000240__en-en__original` | Opposition leaders | Cambodia opposition leaders | Backward | Negative / other |

**Pair 40** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000241__en-en__flipped` | To Taliban | Taliban | Forward | Negative / other |
| `dico_phrasis_0000241__en-en__original` | Taliban | To Taliban | Backward | Negative / other |

**Pair 41** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000249__en-en__flipped` | its first memorial | remembered | Forward | Negative / other |
| `dico_phrasis_0000249__en-en__original` | remembered | its first memorial | Backward | Negative / other |

**Pair 42** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000259__en-en__flipped` | new health care law | health care law | Forward | Negative / other |
| `dico_phrasis_0000259__en-en__original` | health care law | new health care law | Backward | Negative / other |

**Pair 43** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000262__en-en__flipped` | of most critics | Critics | Forward | Negative / other |
| `dico_phrasis_0000262__en-en__original` | Critics | of most critics | Backward | Negative / other |

**Pair 44** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000263__en-en__flipped` | on Muslim Brotherhood | on Brotherhood | Forward | Negative / other |
| `dico_phrasis_0000263__en-en__original` | on Brotherhood | on Muslim Brotherhood | Backward | Negative / other |

**Pair 45** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000271__en-en__flipped` | US stocks | Stocks | Forward | Negative / other |
| `dico_phrasis_0000271__en-en__original` | Stocks | US stocks | Backward | Negative / other |

**Pair 46** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000277__en-en__flipped` | stroke | health problem | Forward | Negative / other |
| `dico_phrasis_0000277__en-en__original` | health problem | stroke | Backward | Negative / other |

**Pair 47** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000279__en-en__flipped` | 11 Afghan children | two Afghan children | Forward | Negative / other |
| `dico_phrasis_0000279__en-en__original` | two Afghan children | 11 Afghan children | Backward | Negative / other |

**Pair 48** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000283__en-en__flipped` | Muslim Brotherhood supporters | Muslim Brotherhood supporter | Forward | Negative / other |
| `dico_phrasis_0000283__en-en__original` | Muslim Brotherhood supporter | Muslim Brotherhood supporters | Backward | Negative / other |

**Pair 49** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000284__en-en__flipped` | on Thursday | Thursday | Forward | Negative / other |
| `dico_phrasis_0000284__en-en__original` | Thursday | on Thursday | Backward | Negative / other |

**Pair 50** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000290__en-en__flipped` | for return | return | Forward | Negative / other |
| `dico_phrasis_0000290__en-en__original` | return | for return | Backward | Negative / other |
