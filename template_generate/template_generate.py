"""Generate NLI sentence pairs from DiCo-NLI phrase pairs.

Each phrase is put into the template of its slot (see phrase_parser.py):

    E   "There is/are NP."           "two dogs"        -> "There are two dogs."
    PP  "There is someone PP."       "on a swing"      -> "There is someone on a swing."
    M   "There is someone MOD."      "rides a bicycle" -> "There is someone riding a bicycle."
    C   the clause as a sentence     "6 Killed"        -> "6 people were killed."

Entity vs PP pairs ("Pakistan" / "in Pakistan") get no shared template. The annotators
treat a PP as entailing its own object, so the PP side is replaced by its object
("There is Pakistan.") and the row gets a rule_hint for whoever runs the NLI model.

Run from the repository root:
    python template_generate/template_generate.py
This writes template_generate/output/sentences_<split>_track1.csv.
"""
import argparse
import csv
import html
import re
from collections import Counter, defaultdict
from pathlib import Path

from phrase_parser import (Lexicon, PhraseClassifier, Phrase, load_spacy, parse_phrases, read_pairs, slot_of)

OUTPUT_DIR = Path(__file__).resolve().parent / 'output'

SMALL_WORDS = {'and', 'of', 'in', 'on', 'at', 'to', 'for', 'the', 'a', 'an', 'by', 'with', 'over', 'as', 'from',
               'after', 'amid', 'into', 'vs'}
QUANTITY_WORDS = {'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
                  'dozens', 'hundreds', 'thousands', 'scores', 'several', 'many', 'both', 'few', 'some', 'all', 'most'}
SINGULAR_DETERMINERS = ('a', 'an', 'one', 'every', 'each', 'another', 'this', 'that')
NO_ARTICLE_STARTS = ('next', 'last', 'this', 'that', 'such', 'what', 'which', 'whose', 'own')
MULTIWORD_PREPOSITIONS = ('in front of', 'next to', 'on top of', 'close to', 'out of', 'because of', 'instead of',
                          'ahead of', 'inside of')
NATIONALITY_ENDING = re.compile(r'.*(ian|ean|ese|ish|ic|i|an)$')
NOT_NATIONALITY = {'former', 'smiling', 'small', 'urban'}

# Nouns that take no "a/an" when bare: "There is water.", "There is police."
MASS_NOUNS = set('''
    water grass snow sand dirt mud rain ice food money police violence unemployment joblessness opposition asylum
    credibility marriage furniture equipment smoke traffic weather evidence information info news advice damage aid
    support music art artwork clothing gear luggage hair fur wood paper metal glass plastic concrete gravel foliage
    scenery terrorism corruption inflation research health security justice peace democracy freedom leadership
    wildlife cattle livestock staff personnel debt revenue sex abuse torture bribery fraud rape footage coverage
    legislation immigration stuff land soil air sunlight sunshine darkness light shade turmoil unrest chaos
'''.split())


# --------------------------------------------------------------------------- text helpers

def is_title_case(text):
    """Headline style: every content word starts with a capital ("Amid Fiscal Impasse")."""
    content = [w for w in text.split() if w[:1].isalpha() and w.lower() not in SMALL_WORDS]
    return len(content) > 1 and all(w[0].isupper() for w in content)


def detokenize(tokens):
    """Join spaCy tokens back into normal text."""
    text = html.unescape(' '.join(tokens).replace('& amp ;', '&').replace('&amp ;', '&'))
    text = re.sub(r"(^| )' (.+?) '( |$)", r"\1'\2'\3", text)          # ' Glee ' star -> 'Glee' star
    text = re.sub(r" (['’]s|n't|'re|'ve|'ll|'d)\b", r"\1", text)       # Egypt 's -> Egypt's
    text = re.sub(r' ([,.;:!?%])', r'\1', text)
    text = re.sub(r'\$ (\d)', r'$\1', text)
    text = re.sub(r"`` | ''", '"', text).replace('``', '"').replace("''", '"')
    return re.sub(r'\s+', ' ', text).strip()


def capitalize(text):
    return text[:1].upper() + text[1:]


def a_or_an(word):
    word = word.lower()
    if re.match(r'(eu|uni|use|one|u[bcfhjkqrstn][aeiou]|ukr|uga|ura|uru|uzb|us\b|u\.s)', word):
        return 'a'
    if re.match(r'(hour|honest|honou?r|heir)', word):
        return 'an'
    if re.match(r'[aeiou]', word):
        return 'an'
    if re.match(r'(fbi|mri|nba|nfl|nhs|sos|x-?ray|\d*8|11|18)', word):
        return 'an'
    return 'a'


def first_cut(tags):
    """Index where post-modifiers start (preposition, relative pronoun, participle); nouns before it hold the head."""
    return next((i for i, t in enumerate(tags) if t in ('IN', 'WDT', 'WP', 'VBN', 'VBG') and i > 0), len(tags))


# --------------------------------------------------------------------------- sentence builder

class SentenceBuilder:
    """Turns classified phrases into sentences.

    Truecasing and article decisions use statistics from all phrases of the corpus
    (no labels), so the builder is created once from every phrase that will be realised.
    """

    def __init__(self, phrases, lexicon, classifier):
        self.phrases = phrases
        self.lex = lexicon
        self.classifier = classifier
        self.spellings = defaultdict(Counter)   # word.lower() -> spellings seen inside non-Title-Case phrases
        self.after_article = Counter()          # words seen within three words after "a/an"
        for phrase in phrases.values():
            tokens = phrase.tokens
            if not is_title_case(phrase.text):
                for i, word in enumerate(tokens):
                    if i > 0 and word[:1].isalpha():
                        self.spellings[word.lower()][word] += 1
            for i, word in enumerate(tokens[:-1]):
                if word.lower() in ('a', 'an'):
                    for following in tokens[i + 1:i + 4]:
                        self.after_article[following.lower()] += 1

    # ---- truecasing

    def truecase_word(self, word, tag):
        seen = self.spellings.get(word.lower())
        if tag in ('NNP', 'NNPS') and seen and seen[word] > 0:
            return word                          # "New" in "New Mexico": the capitalised form is attested
        if seen:   # most frequent spelling; on a tie, the lowercase one
            return max(seen, key=lambda spelling: (seen[spelling], spelling.islower()))
        if tag == 'JJ' and word[:1].isupper() and NATIONALITY_ENDING.match(word.lower()) \
                and word.lower() not in NOT_NATIONALITY:
            return word                          # "Ukrainian"
        if tag in ('NNP', 'NNPS') or (word.isupper() and len(word) > 1):
            return word                          # unseen name or acronym
        lower = word.lower()
        if lower in self.lex.nouns or lower in self.lex.verbs or lower in self.lex.adjectives \
                or tag in ('DT', 'CD', 'IN', 'TO', 'CC', 'PRP$', 'RB', 'JJ', 'MD'):
            return lower
        return word

    def truecase(self, phrase):
        """Lowercase capitals that only come from Title Case or from being the first word."""
        title = is_title_case(phrase.text)
        words = [self.truecase_word(w, t) if w[:1].isupper() and (title or i == 0) else w
                 for i, (w, t) in enumerate(zip(phrase.tokens, phrase.tags))]
        text = detokenize(words)
        if ' - ' not in phrase.text:
            text = re.sub(r'(\S) - (\S)', r'\1-\2', text)
        return text

    # ---- noun phrase grammar

    @staticmethod
    def is_plural(phrase):
        words, tags = phrase.words, phrase.word_tags
        lower = [w.lower() for w in words]
        if lower[0] in SINGULAR_DETERMINERS:
            return False
        for i, word in enumerate(lower[1:-1], 1):            # "man and woman", "Nicaragua, Venezuela"
            if tags[i - 1].startswith('NN') and (
                    (word == 'and' and tags[i + 1][:2] in ('NN', 'DT', 'CD')) or (word == ',' and tags[i + 1][:2] == 'NN')):
                return True
        if tags[0] == 'CD' and lower[0] not in ('1', 'one'):
            return True
        if lower[0] in QUANTITY_WORDS - {'one'}:
            return True
        if tags[-1] in ('VBZ', 'VBP') and lower[-1].endswith('s') and not lower[-1].endswith('ss'):
            return True                                      # "drone strikes" tagged as a verb
        heads = [i for i in range(first_cut(tags)) if tags[i].startswith('NN') or tags[i] == 'CD']
        return bool(heads) and tags[heads[-1]] in ('NNS', 'NNPS')

    def needs_article(self, phrase):
        """A bare singular count noun ("domestic cat") needs "a/an"."""
        words, tags = phrase.words, phrase.word_tags
        lower = [w.lower() for w in words]
        if len(words) == 1 and tags[0].startswith('VB') and not lower[0].endswith('s') and lower[0] in self.lex.nouns:
            tags = ['NN']                                    # "clash" re-read as a noun
        if tags[0] in ('DT', 'PDT', 'CD', 'PRP$', 'PRP', 'POS', '$') or lower[0] in QUANTITY_WORDS:
            return False
        if lower[0] in NO_ARTICLE_STARTS:
            return False
        cut = next((i for i, t in enumerate(tags) if t in ('IN', 'WDT', 'VBN', 'VBG') and i > 0), len(tags))
        if 'POS' in tags[:cut]:                              # "Egypt's minister"
            return False
        if self.is_plural(phrase):
            return False
        heads = [i for i in range(cut) if tags[i].startswith('NN')]
        if not heads:
            return False
        head = heads[-1]
        if tags[head] in ('NNP', 'NNPS') and lower[head] not in self.after_article:
            return False                                     # names: "There is France."
        return tags[head] == 'NN' and lower[head] not in MASS_NOUNS

    def noun_phrase(self, phrase):
        """(noun phrase text, is_plural)."""
        if phrase.words[0] == "'s":                          # "'s president" -> "someone's president"
            return 'someone' + self.truecase(phrase).lstrip(), False
        text = self.truecase(phrase)
        existing = re.match(r'(a|an) (\S+)(.*)', text, re.I)
        if existing:                                         # fix "A orange cat"
            text = a_or_an(existing.group(2)) + ' ' + existing.group(2) + existing.group(3)
        if self.needs_article(phrase):
            text = a_or_an(text) + ' ' + text
        return text, self.is_plural(phrase)

    # ---- verb grammar

    def verb_lemma(self, word, spacy_lemma):
        """Base form of a verb; tries "rides" -> "ride" before "rid"."""
        word = word.lower()
        candidates = [word]
        if word.endswith('s'):
            candidates += [word[:-1], word[:-2]]
            if word.endswith('ies'):
                candidates.append(word[:-3] + 'y')
        candidates.append(spacy_lemma.lower())
        return next((c for c in candidates if c in self.lex.verbs), spacy_lemma.lower())

    def ing_form(self, verb):
        if verb in self.lex.ing_forms:
            return self.lex.ing_forms[verb]
        if verb.endswith('ing'):
            return verb
        if verb == 'be':
            return 'being'
        if verb.endswith('ie'):
            return verb[:-2] + 'ying'
        if verb.endswith('e') and not verb.endswith(('ee', 'ye', 'oe')) and len(verb) > 2:
            return verb[:-1] + 'ing'
        return verb + 'ing'

    # ---- templates

    def entity_sentence(self, phrase):
        text, plural = self.noun_phrase(phrase)
        return f"There {'are' if plural else 'is'} {text.rstrip('.')}."

    def modifier_sentence(self, phrase, phrase_class, reason):
        modifier = self.modifier(phrase, phrase_class, reason)
        return f'There is someone {modifier}.' if modifier else 'There is someone.'

    def modifier(self, phrase, phrase_class, reason):
        """Post-noun modifier for "There is someone ___"; predicates become -ing phrases."""
        words = self.truecase(phrase).split(' ')
        if phrase_class in ('MOD_PP', 'MOD_ING', 'MOD_EN', 'MOD_ADJ'):
            modifier = ' '.join(words)                                   # "on a swing", "wearing a hat"
        elif phrase_class.startswith('PRED_BE'):
            modifier = ' '.join(words[1:])                               # "is running" -> "running"
            if not modifier:
                return ''
        elif phrase_class == 'PRED_TOINF':
            modifier = 'going ' + ' '.join(words)                        # "to marry" -> "going to marry"
        elif phrase.word_tags[0] == 'MD':
            modifier = 'who ' + ' '.join(words)                          # "may delay" -> "who may delay"
        else:
            verb = self.ing_form(self.verb_lemma(phrase.words[0], phrase.lemmas[0]))
            modifier = ' '.join([verb] + words[1:])                      # "rides a bicycle" -> "riding a bicycle"
        if reason == 'dangling' or (len(phrase.words) == 1 and phrase.word_tags[0] in ('IN', 'RP')):
            modifier += ' something'                                     # "dressed in" -> "dressed in something"
        return modifier

    def clause_sentence(self, phrase, reason):
        if reason == 'casualty':
            return self.casualty_sentence(phrase)
        text = self.truecase(phrase)
        return capitalize(text) + ('' if text.endswith(('.', '!', '?')) else '.')

    def casualty_sentence(self, phrase):
        """"six dead" -> "Six people are dead.", "6 Killed" -> "6 people were killed.\""""
        words = self.truecase(phrase).split(' ')
        outcome, number = words[-1].lower(), ' '.join(words[:-1])
        one = number.lower() in ('one', '1')
        who = 'person' if one else 'people'
        subject = f'{number} of {who}' if number.lower() in ('dozens', 'hundreds', 'thousands', 'scores') \
            else f'{number} {who}'
        if outcome in ('dead', 'missing'):
            predicate = ('is ' if one else 'are ') + outcome
        elif outcome in ('killed', 'injured', 'hurt', 'wounded'):
            predicate = ('was ' if one else 'were ') + outcome
        else:
            predicate = 'died'
        return capitalize(f'{subject} {predicate}.')

    def sentence(self, phrase, phrase_class, reason):
        slot = slot_of(phrase_class)
        if slot == 'E':
            return self.entity_sentence(phrase)
        if slot == 'C':
            return self.clause_sentence(phrase, reason)
        return self.modifier_sentence(phrase, phrase_class, reason)

    def object_sentence(self, pp):
        """Entity sentence for the object of a PP ("in Pakistan" -> "There is Pakistan.")."""
        text = pp.text.lower()
        size = next((len(p.split()) for p in MULTIWORD_PREPOSITIONS if text.startswith(p + ' ')), 1)
        if len(pp.tokens) <= size:
            return None
        object_text = ' '.join(pp.tokens[size:])
        obj = self.phrases.get(object_text) or Phrase(object_text, pp.tokens[size:], pp.tags[size:],
                                                      pp.lemmas[size:], 'NP')
        return self.entity_sentence(obj)

    # ---- pairs

    def pair_row(self, a, b):
        """All generated columns for one phrase pair (a = text1, b = text2)."""
        class_a, reason_a = self.classifier.classify(a, b)
        class_b, reason_b = self.classifier.classify(b, a)
        slot_a, slot_b = slot_of(class_a), slot_of(class_b)
        flags, rule_hint = [], ''

        if {slot_a, slot_b} == {'E', 'PP'}:
            pair_type = 'E-PP'
            pp_side = 'a' if slot_a == 'PP' else 'b'
            pp, entity = (a, b) if pp_side == 'a' else (b, a)
            object_sentence = self.object_sentence(pp)
            if object_sentence is None:
                flags.append('pp_without_object')
                sent_a, sent_b = self.sentence(a, class_a, reason_a), self.sentence(b, class_b, reason_b)
            else:
                rule_hint = f'PP_ENTAILS_OBJECT:{pp_side}'
                entity_sentence = self.entity_sentence(entity)
                sent_a, sent_b = (object_sentence, entity_sentence) if pp_side == 'a' \
                    else (entity_sentence, object_sentence)
        else:
            pair_type = '-'.join(sorted((slot_a, slot_b)))
            sent_a, sent_b = self.sentence(a, class_a, reason_a), self.sentence(b, class_b, reason_b)
            frame = {'E': 'entity', 'C': 'clause', 'PP': 'modifier', 'M': 'modifier'}
            if frame[slot_a] != frame[slot_b]:
                flags.append('mixed_frames')

        if any(self.uncertain(p, r) for p, r in ((a, reason_a), (b, reason_b))):
            flags.append('low_confidence')

        return dict(class_a=class_a, class_b=class_b, slot_a=slot_a, slot_b=slot_b, pair_type=pair_type,
                    sent_a=sent_a, sent_b=sent_b, rule_hint=rule_hint, flags=';'.join(flags),
                    domain=self.domain(a, b))

    @staticmethod
    def uncertain(phrase, reason):
        single_capitalised = len(phrase.tokens) == 1 and phrase.text[:1].isupper()
        return reason in ('ambiguous_default', 'single', 'capitalised_noun') or single_capitalised

    @staticmethod
    def domain(a, b):
        """Rough guess: news headline or image caption."""
        def looks_like_headline(phrase):
            return is_title_case(phrase.text) or any(t in ('NNP', 'NNPS') for t in phrase.tags) \
                or (phrase.text[:1].isupper() and phrase.tags[0] not in ('DT', 'CD'))
        return 'headline' if looks_like_headline(a) or looks_like_headline(b) else 'caption'


# --------------------------------------------------------------------------- command line

COLUMNS = ['pair_id', 'split', 'text_a', 'text_b', 'class_a', 'class_b', 'slot_a', 'slot_b', 'pair_type',
           'sent_a', 'sent_b', 'rule_hint', 'flags', 'domain', 'gold_label']


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--splits', nargs='+', default=['train', 'dev'])
    parser.add_argument('--track', type=int, default=1, help='only Track 1 (English) is supported for now')
    parser.add_argument('--output-dir', type=Path, default=OUTPUT_DIR)
    args = parser.parse_args()

    pairs = {split: read_pairs(split, args.track) for split in args.splits}
    texts = {row[key] for rows in pairs.values() for row in rows for key in ('text1', 'text2')}
    phrases = parse_phrases(texts)
    lexicon = Lexicon(load_spacy())
    builder = SentenceBuilder(phrases, lexicon, PhraseClassifier(lexicon))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for split, rows in pairs.items():
        out_rows = []
        for row in rows:
            out = dict(pair_id=row['pair_id'], split=split, text_a=row['text1'], text_b=row['text2'])
            out.update(builder.pair_row(phrases[row['text1']], phrases[row['text2']]))
            out['gold_label'] = row.get('label', '')
            out_rows.append(out)
        path = args.output_dir / f'sentences_{split}_track{args.track}.csv'
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(out_rows)
        print(f'{split}: {len(out_rows)} pairs -> {path}')


if __name__ == '__main__':
    main()
