"""Score the phrase classifier against hand-labelled phrases.

Label sets (labelled by hand from the phrase and its partner, without looking at
the classifier's output):

    gold_set.csv     200 phrases. The rules were tuned on its errors, so its score is optimistic.
    heldout_set.csv  100 phrases. Scored once, blind, before the single-word partner rules
                     were added (95.5% then). Later scores are slightly optimistic too.

Labels: E entity, M modifier, P predicate, C clause, F fragment.
Each set has two strata: "hard" phrases (single capitalised words, Title Case phrases, and
phrases whose class depends on benepar) and "easy" ones, sampled equally. The overall score
weights each stratum by its share of all phrases.

"exact" compares the five labels. "template" counts M and P as the same, because predicates
are turned into modifiers and land in the same template.

Run from the repository root:
    python template_generate/test/score_parser.py
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from phrase_parser import Lexicon, PhraseClassifier, load_spacy, parse_phrases  # noqa: E402

# how many of all English train+dev phrases fall in each stratum (the pools the samples were drawn from)
POOL_SIZES = {
    'gold_set.csv': {'hard': 538, 'easy': 2974},
    'heldout_set.csv': {'hard': 438, 'easy': 2874},
}


def label_of(phrase_class):
    if phrase_class == 'ENTITY':
        return 'E'
    if phrase_class == 'CLAUSE':
        return 'C'
    if phrase_class == 'FRAG_POSS':
        return 'F'
    return 'M' if phrase_class.startswith('MOD') else 'P'


def same_template(label):
    return 'M' if label == 'P' else label


def score(file_name, classifier):
    with open(HERE / file_name, encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    phrases = parse_phrases({r['phrase'] for r in rows} | {r['partner'] for r in rows})

    correct = {(stratum, level): 0 for stratum in ('hard', 'easy') for level in ('exact', 'template')}
    totals = {'hard': 0, 'easy': 0}
    errors = []
    for row in rows:
        phrase_class, _ = classifier.classify(phrases[row['phrase']], phrases[row['partner']])
        predicted, gold = label_of(phrase_class), row['slot']
        totals[row['stratum']] += 1
        correct[row['stratum'], 'exact'] += predicted == gold
        correct[row['stratum'], 'template'] += same_template(predicted) == same_template(gold)
        if predicted != gold:
            errors.append(f"    {row['phrase']!r} (partner {row['partner']!r}): gold {gold}, predicted {phrase_class}")

    pool = POOL_SIZES[file_name]
    share = {s: pool[s] / sum(pool.values()) for s in pool}
    print(f'{file_name} ({len(rows)} phrases)')
    for level in ('exact', 'template'):
        weighted = sum(share[s] * correct[s, level] / totals[s] for s in totals)
        print(f"  {level:8}  easy {correct['easy', level]}/{totals['easy']}  "
              f"hard {correct['hard', level]}/{totals['hard']}  weighted {weighted:.1%}")
    print('  errors:' if errors else '  no errors')
    print('\n'.join(errors))


def main():
    classifier = PhraseClassifier(Lexicon(load_spacy()))
    for file_name in POOL_SIZES:
        score(file_name, classifier)
        print()


if __name__ == '__main__':
    main()
