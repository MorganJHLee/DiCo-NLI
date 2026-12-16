"""Parse DiCo-NLI phrases and sort them into template slots.

A phrase gets a *class* (e.g. MOD_PP, PRED_FINITE) and, from that, a *slot*:

    E   entity      "two dogs", "Pakistan"            -> "There is/are NP."
    PP  PP modifier "on a swing"                      -> "There is someone PP."
    M   modifier    "wearing a hat", "runs"           -> "There is someone MOD."
                    (predicates such as "runs" are turned into modifiers: "running")
    C   clause      "Volcano erupts", "six dead"      -> the clause as a sentence

Parsing uses spaCy (POS tags, lemmas) and benepar (constituency label of the
whole phrase). Parses are cached in a JSON file because benepar is slow.

Some phrases are ambiguous out of context ("talks", "Kills"). For those the
classifier looks at the other phrase of the pair, so call classify(phrase, partner).

Run from the repository root to parse all English phrases and print slot counts:
    python template_generate/phrase_parser.py
"""
import csv
import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA_DIR = REPO / 'final_data'
CACHE_FILE = Path(__file__).resolve().parent / 'cache' / 'phrase_parses.json'


# --------------------------------------------------------------------------- phrases

@dataclass
class Phrase:
    """One parsed phrase.

    tokens/tags/lemmas are spaCy's output. words/word_tags are the same with
    hyphenated words joined ("gang - raped" -> "gang-raped"), which the rules use.
    label is benepar's constituent label for the whole phrase (NP, PP, S, ...).
    """
    text: str
    tokens: list
    tags: list
    lemmas: list
    label: str
    words: list = field(init=False)
    word_tags: list = field(init=False)

    def __post_init__(self):
        self.words, self.word_tags = merge_hyphens(self.tokens, self.tags)

    def to_json(self):
        return dict(tokens=self.tokens, tags=self.tags, lemmas=self.lemmas, label=self.label)


def merge_hyphens(tokens, tags):
    """Join "word - word" into one word tagged like its last part.

    A joined -ing/-ed word in front of a noun acts as an adjective
    ("record-setting heat wave").
    """
    words, word_tags = list(tokens), list(tags)
    i = 0
    while i < len(words) - 2:
        if word_tags[i + 1] == 'HYPH':
            words[i:i + 3] = [words[i] + '-' + words[i + 2]]
            word_tags[i:i + 3] = [word_tags[i + 2]]
        else:
            i += 1
    for i in range(len(words) - 1):
        next_tag = word_tags[i + 1]
        if '-' in words[i] and word_tags[i] in ('VBG', 'VBN') and (next_tag.startswith('NN') or next_tag == 'JJ'):
            word_tags[i] = 'JJ'
    return words, word_tags


def load_spacy(with_benepar=False):
    import spacy
    nlp = spacy.load('en_core_web_md')
    if with_benepar:
        import benepar  # noqa: F401  (registers the "benepar" pipe)
        nlp.add_pipe('benepar', config={'model': 'benepar_en3'})
    return nlp


def parse_phrases(texts, cache_file=CACHE_FILE):
    """Return {text: Phrase}, parsing only phrases that are not in the cache yet."""
    cache = json.loads(cache_file.read_text(encoding='utf-8')) if cache_file.exists() else {}
    missing = sorted(set(texts) - set(cache))
    if missing:
        nlp = load_spacy(with_benepar=True)
        for text, doc in zip(missing, nlp.pipe(missing)):
            first_sentence = next(doc.sents)
            labels = first_sentence._.labels
            cache[text] = dict(tokens=[t.text for t in doc], tags=[t.tag_ for t in doc],
                               lemmas=[t.lemma_ for t in doc], label=labels[0] if labels else '-')
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(cache, ensure_ascii=False), encoding='utf-8')
    return {text: Phrase(text, **cache[text]) for text in sorted(texts)}   # sorted: same order on every run


def read_pairs(split, track=1, data_dir=DATA_DIR):
    """Original-direction rows of a split: one per source pair."""
    path = data_dir / split / f'dico_nli_{split}_track{track}_participant_labeled.csv'
    with open(path, encoding='utf-8') as f:
        return [row for row in csv.DictReader(f) if row['instance_id'].endswith('__original')]


# --------------------------------------------------------------------------- lexicon

class Lexicon:
    """Word lists from spaCy's English lemmatizer tables (derived from WordNet)."""

    def __init__(self, nlp):
        lookups = nlp.get_pipe('lemmatizer').lookups
        index = lookups.get_table('lemma_index')
        self.nouns = set(index['noun'])
        self.verbs = set(index['verb'])
        self.adjectives = set(index['adj'])
        # irregular -ing forms such as running, sitting, lying
        self.ing_forms = {}
        for form, lemmas in lookups.get_table('lemma_exc')['verb'].items():
            if form.endswith('ing'):
                for lemma in lemmas:
                    self.ing_forms.setdefault(lemma, form)


def singular_candidates(word):
    """Possible base forms of a word that may end in -s/-es/-ies."""
    word = word.lower()
    candidates = [word]
    if word.endswith('ies'):
        candidates.append(word[:-3] + 'y')
    if word.endswith('es'):
        candidates.append(word[:-2])
    if word.endswith('s'):
        candidates.append(word[:-1])
    return candidates


# --------------------------------------------------------------------------- classification

BE = {'is', 'are', 'was', 'were', 'be', 'been', 'am'}
MULTIWORD_PREPOSITIONS = ('next to', 'in front of', 'on top of', 'close to', 'out of', 'because of',
                          'according to', 'instead of', 'ahead of')
PREPOSITION_LIKE = {'inside', 'outside', 'near', 'atop', 'upon', 'amid', 'underwater', 'upside-down', 'beside',
                    'behind', 'across', 'along', 'toward', 'towards', 'down', 'up'}
QUANTITY_STARTS = ('at least', 'more than', 'about ', 'up to', 'over ', 'nearly ', 'almost ',
                   'dozens', 'hundreds', 'scores', 'thousands')
NUMBER_WORDS = {'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten',
                'dozens', 'hundreds', 'thousands'}
CASUALTY_WORDS = {'dead', 'killed', 'injured', 'hurt', 'missing', 'wounded', 'die', 'dies', 'died'}
PARTICLES = {'back', 'up', 'down', 'off', 'out', 'away', 'to', 'higher', 'lower', 'together'}
DANGLING_ENDINGS = {'of', 'with', 'to', 'for', 'at', 'from', 'into'}
PARTICLE_ENDINGS = {'up', 'down', 'out', 'off', 'away', 'back', 'over', 'on', 'in'}
FINITE_VERB_TAGS = ('VBZ', 'VBD', 'VBP', 'MD')
VERB_LIKE_CLASSES = ('PRED', 'MOD_ING', 'MOD_EN', 'CLAUSE')


def slot_of(phrase_class):
    """Template slot of a phrase class: E, PP, M or C."""
    if phrase_class in ('ENTITY', 'FRAG_POSS'):
        return 'E'
    if phrase_class == 'CLAUSE':
        return 'C'
    if phrase_class == 'MOD_PP':
        return 'PP'
    return 'M'


class PhraseClassifier:

    def __init__(self, lexicon):
        self.lex = lexicon

    # ---- word tests

    def is_noun_and_verb(self, word):
        candidates = singular_candidates(word)
        return any(c in self.lex.nouns for c in candidates) and any(c in self.lex.verbs for c in candidates)

    def is_single_noun_and_verb(self, phrase):
        """One word that can be a noun or a verb: "strikes", "leaps", "work"."""
        return len(phrase.words) == 1 and self.is_noun_and_verb(phrase.words[0])

    def is_single_verb_like(self, phrase):
        """One word with a verb reading, including -ing words with a verb stem ("reclining")."""
        if len(phrase.words) != 1:
            return False
        word = phrase.words[0].lower()
        candidates = singular_candidates(word)
        if word.endswith('ing'):
            candidates += [word[:-3], word[:-3] + 'e', word[:-4]]
        return any(c in self.lex.verbs for c in candidates)

    # ---- classification

    def classify(self, phrase, partner=None):
        """Return (class, reason). The partner phrase settles ambiguous cases."""
        phrase_class, reason = self.classify_alone(phrase)
        if partner is None:
            return ('ENTITY', 'ambiguous_default') if phrase_class == 'AMBIGUOUS' else (phrase_class, reason)
        partner_class, _ = self.classify_alone(partner)

        # "Close up" next to "A close-up view": the noun reading wins over the verb + particle rule
        if reason == 'verb_particle' and partner_class == 'ENTITY' and partner.word_tags[0] in ('DT', 'CD'):
            return 'ENTITY', 'particle_overruled_by_partner'

        # one noun-or-verb word ("leaps", "strikes") follows its partner
        if phrase_class in ('ENTITY', 'PRED_FINITE', 'PRED_BASE') and self.is_single_noun_and_verb(phrase) \
                and not self.is_single_noun_and_verb(partner):
            if partner_class == 'AMBIGUOUS':
                partner_class = 'ENTITY'
            if phrase_class == 'ENTITY' and partner_class.startswith(VERB_LIKE_CLASSES):
                return self.as_verb(phrase), 'single_word_by_partner'
            if phrase_class.startswith('PRED') and partner_class == 'ENTITY':
                return 'ENTITY', 'single_word_by_partner'

        # one verb-only or -ing word read as a noun ("reclining", "abdicates") follows a verb-like partner
        if phrase_class == 'ENTITY' and self.is_single_verb_like(phrase) and not self.is_single_noun_and_verb(phrase) \
                and partner_class.startswith(VERB_LIKE_CLASSES):
            if phrase.words[0].lower().endswith('ing'):
                return 'MOD_ING', 'single_word_by_partner'
            return self.as_verb(phrase), 'single_word_by_partner'

        # "Ukraine talks": noun compound, unless the partner is a clause or predicate
        if phrase_class == 'AMBIGUOUS':
            if partner_class == 'CLAUSE' or partner_class.startswith('PRED'):
                return 'CLAUSE', 'ambiguous_by_partner'
            return 'ENTITY', 'ambiguous_default'
        return phrase_class, reason

    @staticmethod
    def as_verb(phrase):
        return 'PRED_FINITE' if phrase.words[0].lower().endswith('s') else 'PRED_BASE'

    def classify_alone(self, phrase):
        """Classify a phrase without context. Rules are tried in order; the first match wins."""
        words, tags, label = phrase.words, phrase.word_tags, phrase.label
        lower = [w.lower() for w in words]
        text = phrase.text.lower()
        n = len(words)
        first, first_tag = lower[0], tags[0]
        ends_in_preposition = n > 1 and (
            (tags[-1] in ('IN', 'RP', 'TO') and lower[-1] not in PARTICLE_ENDINGS) or lower[-1] in DANGLING_ENDINGS)
        dangling = 'dangling' if ends_in_preposition else ''

        # possessive fragment: "'s president"
        if first == "'s" or (first == "'" and n > 1 and lower[1] == 's'):
            return 'FRAG_POSS', ''

        # casualty headline: "six dead", "6 Killed", "Up to 50 dead"
        if lower[-1] in CASUALTY_WORDS and n <= 5 and (
                first_tag == 'CD' or text.startswith(QUANTITY_STARTS) or first in ('dozens', 'hundreds', 'scores')):
            return 'CLAUSE', 'casualty'

        # quantity: "at least 13", "about 60", "over 70"
        if text.startswith(('at least', 'more than', 'up to')) \
                or (first in ('about', 'nearly', 'almost') and n > 1 and (tags[1] == 'CD' or lower[1] in NUMBER_WORDS)) \
                or (first == 'over' and n == 2 and tags[1] == 'CD'):
            return 'ENTITY', 'quantity'

        # money: "$ 200 million"
        if words[0] == '$' or words[0].startswith('€'):
            return 'ENTITY', 'money'

        # prepositional phrase: "on a swing", "next to a cow", "outside"
        if text.startswith(MULTIWORD_PREPOSITIONS) or first_tag == 'IN' \
                or (first == 'to' and n > 1 and tags[1] != 'VB') or first in PREPOSITION_LIKE:
            return 'MOD_PP', dangling

        # infinitive: "to marry"
        if first == 'to' and n > 1 and tags[1] == 'VB':
            return 'PRED_TOINF', ''

        # "being petted" is a modifier
        if first == 'being' and n > 1 and tags[1] in ('VBN', 'VBG'):
            return 'MOD_EN', 'being'

        # be + verb: "is running", "are parked", "is"
        if first in BE:
            if n > 1 and tags[1] == 'VBG':
                return 'PRED_BE_ING', dangling
            if n > 1 and tags[1] == 'VBN':
                return 'PRED_BE_EN', ''
            return 'PRED_BE_OTHER', ''

        # noun-or-verb word + particle is a verb phrase: "hands back", "Mauls To Death"
        if n >= 2 and lower[1] in PARTICLES and first_tag[:2] in ('NN', 'VB') and self.is_noun_and_verb(words[0]):
            return ('PRED_FINITE' if first.endswith('s') else 'PRED_BASE'), 'verb_particle'

        # Title Case noun the tagger read as a verb: "Blaze", "Plane", "Record $ 38 bn"
        if first_tag == 'VB' and words[0][0].isupper() and first in self.lex.nouns:
            return 'ENTITY', 'capitalised_noun'

        # verb-initial phrases
        if first_tag == 'VBG':
            return 'MOD_ING', dangling
        if first_tag == 'VBN' and label != 'NP':
            return 'MOD_EN', dangling
        if first_tag in FINITE_VERB_TAGS and label != 'NP':
            return 'PRED_FINITE', dangling
        if first_tag == 'VB' and label != 'NP' and n > 1:
            return 'PRED_BASE', ''
        if first_tag == 'VB' and n == 1:
            return 'PRED_BASE', 'single'

        # adjective or adverb without a noun: "dead", "upside-down"
        if first_tag in ('JJ', 'JJR', 'RB') and not any(t.startswith('NN') for t in tags):
            return 'MOD_ADJ', ''

        # noun + verb: a headline clause ("Volcano erupts"), unless the only verb can also be
        # a plural noun ("Ukraine talks") -> ambiguous, decided by the partner
        verb_positions = [i for i, t in enumerate(tags[1:], 1) if t in FINITE_VERB_TAGS]
        if verb_positions and label in ('S', 'SINV', 'FRAG', 'VP'):
            if verb_positions == [n - 1] and tags[-1] in ('VBZ', 'VBP') \
                    and any(c in self.lex.nouns for c in singular_candidates(words[-1])):
                return 'AMBIGUOUS', 'noun_or_verb'
            return 'CLAUSE', ''

        # reduced passive headline: "19 hurt"
        if 'VBN' in tags[1:] and label == 'S':
            return 'CLAUSE', 'reduced'

        return 'ENTITY', ''


# --------------------------------------------------------------------------- command line

def main():
    pairs = [row for split in ('train', 'dev') for row in read_pairs(split)]
    texts = {row['text1'] for row in pairs} | {row['text2'] for row in pairs}
    phrases = parse_phrases(texts)
    classifier = PhraseClassifier(Lexicon(load_spacy()))
    slots = Counter()
    for row in pairs:
        a, b = phrases[row['text1']], phrases[row['text2']]
        slots[slot_of(classifier.classify(a, b)[0])] += 1
        slots[slot_of(classifier.classify(b, a)[0])] += 1
    total = sum(slots.values())
    print(f'{len(pairs)} pairs, {len(phrases)} unique phrases')
    for slot, count in slots.most_common():
        print(f'  {slot:3} {count:5}  {count / total:6.1%}')


if __name__ == '__main__':
    main()
