# DiCo-NLI evaluation

Results from combined\_composed\_dev/scores.json

## Notes

The ordered matcher can use a verb analysis alongside the original words. It compares eligible verb forms, progressives and infinitives through shared WordNet verb senses and directional hypernym links. These matches can combine with source-token deletion.

## Scores

| Metric | Score | Interpretation |
| --- | ---: | --- |
| Weighted F1 | 0.589 | Label F1 weighted by gold frequency |
| SoftCons | 0.570 | Compatible predictions on 158 of 277 reversible pairs |
| HardCons | 0.520 | Both directions correct on 144 of 277 reversible pairs |
| Macro F1 | 0.566 | Mean F1 across labels present in the reference |
| Accuracy | 58.3% | 385 of 660 instances labeled correctly |

## Directional consistency

| Pair outcome | Count | Share of reversible pairs |
| --- | ---: | ---: |
| Both directions correct | 144 | 52.0% |
| Consistent but incorrect | 14 | 5.1% |
| Failed reversal | 119 | 43.0% |
| **Total** | 277 | 100% |

## Results by label

Support counts gold instances. TP, FP and FN denote true positives, false positives and false negatives.

| Label | Support | Predicted | TP | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Forward | 190 | 147 | 129 | 18 | 61 | 0.878 | 0.679 | 0.766 |
| Backward | 190 | 146 | 129 | 17 | 61 | 0.884 | 0.679 | 0.768 |
| Equivalent | 174 | 32 | 30 | 2 | 144 | 0.938 | 0.172 | 0.291 |
| Negative / other | 106 | 335 | 97 | 238 | 9 | 0.290 | 0.915 | 0.440 |

## Confusion matrix

| Gold ↓ / Predicted → | Forward | Backward | Equivalent | Negative / other |
| --- | ---: | ---: | ---: | ---: |
| Forward | 129 | 2 | 1 | 58 |
| Backward | 2 | 129 | 1 | 58 |
| Equivalent | 11 | 11 | 30 | 122 |
| Negative / other | 5 | 4 | 0 | 97 |

## Pair errors

The scorer recorded details for **50 of 133** incorrectly classified pairs.

Phrase text comes from dico\_nli\_dev\_track1\_reference.csv.

**Pair 1** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000008__en-en__flipped` | Iran nuclear experts and also world powers | World powers and Iran | Forward | Negative / other |
| `dico_phrasis_0000008__en-en__original` | World powers and Iran | Iran nuclear experts and also world powers | Backward | Negative / other |

**Pair 2** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000018__en-en__flipped` | of all Rage rallies | march of anger | Forward | Negative / other |
| `dico_phrasis_0000018__en-en__original` | march of anger | of all Rage rallies | Backward | Negative / other |

**Pair 3** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000021__en-en__flipped` | Six killed | One dead | Forward | Negative / other |
| `dico_phrasis_0000021__en-en__original` | One dead | Six killed | Backward | Negative / other |

**Pair 4** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000034__en-en__flipped` | Venezuela Government , Opposition Head | Venezuelan opposition leader | Forward | Negative / other |
| `dico_phrasis_0000034__en-en__original` | Venezuelan opposition leader | Venezuela Government , Opposition Head | Backward | Negative / other |

**Pair 5** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000059__en-en__flipped` | for costa concordia shipwreck disaster | over Costa Concordia disaster | Forward | Negative / other |
| `dico_phrasis_0000059__en-en__original` | over Costa Concordia disaster | for costa concordia shipwreck disaster | Backward | Negative / other |

**Pair 6** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000070__en-en__flipped` | for huge democracy rally | for democracy march | Forward | Negative / other |
| `dico_phrasis_0000070__en-en__original` | for democracy march | for huge democracy rally | Backward | Negative / other |

**Pair 7** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000078__en-en__flipped` | in Afghan city | in Afghanistan | Forward | Negative / other |
| `dico_phrasis_0000078__en-en__original` | in Afghanistan | in Afghan city | Backward | Negative / other |

**Pair 8** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000087__en-en__flipped` | as national security adviser | as his security adviser | Forward | Negative / other |
| `dico_phrasis_0000087__en-en__original` | as his security adviser | as national security adviser | Backward | Negative / other |

**Pair 9** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000101__en-en__flipped` | A biker | A person | Forward | Negative / other |
| `dico_phrasis_0000101__en-en__original` | A person | A biker | Backward | Negative / other |

**Pair 10** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000118__en-en__flipped` | through the tall green grass | on the grass | Forward | Negative / other |
| `dico_phrasis_0000118__en-en__original` | on the grass | through the tall green grass | Backward | Negative / other |

**Pair 11** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000125__en-en__flipped` | in an overgrown green grassy field | through green grass | Forward | Negative / other |
| `dico_phrasis_0000125__en-en__original` | through green grass | in an overgrown green grassy field | Backward | Negative / other |

**Pair 12** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000141__en-en__flipped` | in front of a pool | at a pool | Forward | Negative / other |
| `dico_phrasis_0000141__en-en__original` | at a pool | in front of a pool | Backward | Negative / other |

**Pair 13** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000162__en-en__flipped` | of every horse | a horse | Forward | Negative / other |
| `dico_phrasis_0000162__en-en__original` | a horse | of every horse | Backward | Negative / other |

**Pair 14** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000190__en-en__flipped` | The brownish and white dogs | The tan and white dog | Forward | Negative / other |
| `dico_phrasis_0000190__en-en__original` | The tan and white dog | The brownish and white dogs | Backward | Negative / other |

**Pair 15** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000198__en-en__flipped` | a chocolate bar | a candy bar | Forward | Negative / other |
| `dico_phrasis_0000198__en-en__original` | a candy bar | a chocolate bar | Backward | Negative / other |

**Pair 16** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000219__en-en__flipped` | around the flat snowy street | across the snow | Forward | Negative / other |
| `dico_phrasis_0000219__en-en__original` | across the snow | around the flat snowy street | Backward | Negative / other |

**Pair 17** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000221__en-en__flipped` | in a grassy green field | in a yard | Forward | Negative / other |
| `dico_phrasis_0000221__en-en__original` | in a yard | in a grassy green field | Backward | Negative / other |

**Pair 18** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000223__en-en__flipped` | of a brown bull | while a bull | Forward | Negative / other |
| `dico_phrasis_0000223__en-en__original` | while a bull | of a brown bull | Backward | Negative / other |

**Pair 19** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000226__en-en__flipped` | through a green yard | through the grass | Forward | Negative / other |
| `dico_phrasis_0000226__en-en__original` | through the grass | through a green yard | Backward | Negative / other |

**Pair 20** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000249__en-en__flipped` | its first memorial | remembered | Forward | Negative / other |
| `dico_phrasis_0000249__en-en__original` | remembered | its first memorial | Backward | Negative / other |

**Pair 21** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000277__en-en__flipped` | stroke | health problem | Forward | Negative / other |
| `dico_phrasis_0000277__en-en__original` | health problem | stroke | Backward | Negative / other |

**Pair 22** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000303__en-en__flipped` | in prayer and song | prays | Forward | Negative / other |
| `dico_phrasis_0000303__en-en__original` | prays | in prayer and song | Backward | Negative / other |

**Pair 23** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000328__en-en__flipped` | in NW Pakistan | in Pak | Forward | Negative / other |
| `dico_phrasis_0000328__en-en__original` | in Pak | in NW Pakistan | Backward | Negative / other |

**Pair 24** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000345__en-en__flipped` | after Zimmerman | George Zimmerman | Forward | Negative / other |
| `dico_phrasis_0000345__en-en__original` | George Zimmerman | after Zimmerman | Backward | Negative / other |

**Pair 25** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000350__en-en__flipped` | of all people | 8-10 people | Forward | Negative / other |
| `dico_phrasis_0000350__en-en__original` | 8-10 people | of all people | Backward | Negative / other |

**Pair 26** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000370__en-en__flipped` | on Syria military action | over Syria action | Forward | Negative / other |
| `dico_phrasis_0000370__en-en__original` | over Syria action | on Syria military action | Backward | Negative / other |

**Pair 27** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000432__en-en__flipped` | with a black top and a necklace | with a big necklace | Forward | Negative / other |
| `dico_phrasis_0000432__en-en__original` | with a big necklace | with a black top and a necklace | Backward | Negative / other |

**Pair 28** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000452__en-en__flipped` | A small orange and white dog | A brownish and white dog | Forward | Negative / other |
| `dico_phrasis_0000452__en-en__original` | A brownish and white dog | A small orange and white dog | Backward | Negative / other |

**Pair 29** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000497__en-en__flipped` | of some runway | from the airport | Forward | Negative / other |
| `dico_phrasis_0000497__en-en__original` | from the airport | of some runway | Backward | Negative / other |

**Pair 30** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000499__en-en__flipped` | inside a cow-schemed , fur-covered dome | inside and black and white furry enclosure | Forward | Negative / other |
| `dico_phrasis_0000499__en-en__original` | inside and black and white furry enclosure | inside a cow-schemed , fur-covered dome | Backward | Negative / other |

**Pair 31** · SoftCons 1 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000514__en-en__flipped` | from a bird feeder | from the feeder | Forward | Equivalent |
| `dico_phrasis_0000514__en-en__original` | from the feeder | from a bird feeder | Backward | Equivalent |

**Pair 32** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000568__en-en__flipped` | A red and white double decker bus is parked | Parked white double decker bus | Forward | Negative / other |
| `dico_phrasis_0000568__en-en__original` | Parked white double decker bus | A red and white double decker bus is parked | Backward | Negative / other |

**Pair 33** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000616__en-en__flipped` | The wall-mounted flat-screen TV | of a television screen | Forward | Negative / other |
| `dico_phrasis_0000616__en-en__original` | of a television screen | The wall-mounted flat-screen TV | Backward | Negative / other |

**Pair 34** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000619__en-en__flipped` | A group of people | Six people | Forward | Negative / other |
| `dico_phrasis_0000619__en-en__original` | Six people | A group of people | Backward | Negative / other |

**Pair 35** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000641__en-en__flipped` | In Bhutto Death | over Bhutto murder | Equivalent | Negative / other |
| `dico_phrasis_0000641__en-en__original` | over Bhutto murder | In Bhutto Death | Equivalent | Negative / other |

**Pair 36** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000711__en-en__flipped` | of bribing | to pay off | Equivalent | Negative / other |
| `dico_phrasis_0000711__en-en__original` | to pay off | of bribing | Equivalent | Negative / other |

**Pair 37** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000712__en-en__flipped` | Microsoft's productivity-software suite | Microsoft Office | Equivalent | Negative / other |
| `dico_phrasis_0000712__en-en__original` | Microsoft Office | Microsoft's productivity-software suite | Equivalent | Negative / other |

**Pair 38** · SoftCons 1 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000721__en-en__flipped` | Rabbi Ovadia Yosef | Ovadia Yosef | Equivalent | Forward |
| `dico_phrasis_0000721__en-en__original` | Ovadia Yosef | Rabbi Ovadia Yosef | Equivalent | Backward |

**Pair 39** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000724__en-en__flipped` | a man and a woman | A woman and a man | Equivalent | Negative / other |
| `dico_phrasis_0000724__en-en__original` | A woman and a man | a man and a woman | Equivalent | Negative / other |

**Pair 40** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000731__en-en__flipped` | inside a swimming pool | in the pool | Equivalent | Negative / other |
| `dico_phrasis_0000731__en-en__original` | in the pool | inside a swimming pool | Equivalent | Negative / other |

**Pair 41** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000733__en-en__flipped` | through grass | across the grassy area | Equivalent | Negative / other |
| `dico_phrasis_0000733__en-en__original` | across the grassy area | through grass | Equivalent | Negative / other |

**Pair 42** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000743__en-en__flipped` | is underwater | submerged in water | Equivalent | Negative / other |
| `dico_phrasis_0000743__en-en__original` | submerged in water | is underwater | Equivalent | Negative / other |

**Pair 43** · SoftCons 1 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000752__en-en__flipped` | immersed in water | in water | Equivalent | Forward |
| `dico_phrasis_0000752__en-en__original` | in water | immersed in water | Equivalent | Backward |

**Pair 44** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000801__en-en__flipped` | towards the shore | in the direction of the shoreline | Equivalent | Negative / other |
| `dico_phrasis_0000801__en-en__original` | in the direction of the shoreline | towards the shore | Equivalent | Negative / other |

**Pair 45** · SoftCons 1 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000808__en-en__flipped` | A beagle | the dog of the beagle breed | Equivalent | Backward |
| `dico_phrasis_0000808__en-en__original` | the dog of the beagle breed | A beagle | Equivalent | Forward |

**Pair 46** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000811__en-en__flipped` | on a beach | at a shoreline | Equivalent | Negative / other |
| `dico_phrasis_0000811__en-en__original` | at a shoreline | on a beach | Equivalent | Negative / other |

**Pair 47** · SoftCons 1 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000815__en-en__flipped` | is running | moving at a run | Equivalent | Backward |
| `dico_phrasis_0000815__en-en__original` | moving at a run | is running | Equivalent | Forward |

**Pair 48** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000817__en-en__flipped` | on rocks next to water | on a rocky seashore | Equivalent | Negative / other |
| `dico_phrasis_0000817__en-en__original` | on a rocky seashore | on rocks next to water | Equivalent | Negative / other |

**Pair 49** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000825__en-en__flipped` | through the snow | across snow-covered ground | Equivalent | Negative / other |
| `dico_phrasis_0000825__en-en__original` | across snow-covered ground | through the snow | Equivalent | Negative / other |

**Pair 50** · SoftCons 0 · HardCons 0

| Instance ID | Premise | Hypothesis | Gold | Predicted |
| --- | --- | --- | --- | --- |
| `dico_phrasis_0000833__en-en__flipped` | holding a baseball | with a baseball | Equivalent | Negative / other |
| `dico_phrasis_0000833__en-en__original` | with a baseball | holding a baseball | Equivalent | Negative / other |
