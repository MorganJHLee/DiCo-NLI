"""Ordered phrase matching with deletion, hypernyms, synonyms and noun plurals."""

from functools import lru_cache

import nltk
from nltk.corpus import wordnet as wn

from .hypernym_closure import is_hyponym_of_any
from .word_deletion import is_subsequence


@lru_cache(maxsize=16384)
def token_entails(source, target):
    if source == target:
        return True
    target_senses = set(wn.synsets(target))
    return bool(target_senses) and is_hyponym_of_any(source, target_senses)


@lru_cache(maxsize=16384)
def literal_synsets(term):
    """Keep senses that explicitly list this spelling as a lemma."""
    return frozenset(
        sense for sense in wn.synsets(term)
        if any(lemma.casefold() == term for lemma in sense.lemma_names())
    )


@lru_cache(maxsize=16384)
def matches_with_synonyms(source, target):
    return (
        source == target
        or not literal_synsets(source).isdisjoint(literal_synsets(target))
        or token_entails(source, target)
    )


@lru_cache(maxsize=16384)
def matches_with_plurals(source, target):
    if matches_with_synonyms(source, target):
        return True
    # WordNet can give several noun base forms for one spelling, e.g. "axes".
    return source.endswith("s") and target in wn._morphy(source, wn.NOUN)


def spans_starting_at(tokens, start):
    """Yield the next position and term for each valid span starting here."""
    yield start + 1, tokens[start]
    for size in (2, 3):
        end = start + size
        if end <= len(tokens):
            term = "_".join(tokens[start:end])
            if literal_synsets(term):
                yield end, term


def entails_with_multiwords(source, target):
    target_spans = [list(spans_starting_at(target, j)) for j in range(len(target))]
    # At each source position, keep all target prefix lengths matched so far.
    reachable = [set() for _ in range(len(source) + 1)]
    reachable[0].add(0)
    for i in range(len(source)):
        if len(target) in reachable[i]:
            return True
        reachable[i + 1].update(reachable[i])  # Delete this source token.
        for source_end, source_term in spans_starting_at(source, i):
            for j in reachable[i]:
                for target_end, target_term in target_spans[j]:
                    if matches_with_plurals(source_term, target_term):
                        reachable[source_end].add(target_end)
    return len(target) in reachable[-1]


BE_FORMS = {"am", "is", "are", "was", "were", "be", "been", "being"}


@lru_cache(maxsize=16384)
def verb_lemmas(token):
    return frozenset(wn._morphy(token, wn.VERB))


def verb_units(tokens, progressive):
    """Keep verb particles and modifiers; optionally group adjacent be + V-ing."""
    units = []
    for token in tokens:
        if (progressive and units and units[-1][0] in BE_FORMS
                and token.endswith("ing") and verb_lemmas(token)):
            units[-1] = (token, True)
        else:
            units.append((token, False))
    return units


def same_verb_phrase(left, right, progressive=False):
    left_units = verb_units(left, progressive)
    right_units = verb_units(right, progressive)
    if len(left_units) != len(right_units):
        return False

    for (a, a_progressive), (b, b_progressive) in zip(left_units, right_units):
        if a == b:
            continue
        if verb_lemmas(a).isdisjoint(verb_lemmas(b)):
            return False
        # Both "dogs" and "dog" can be verbs. Preserve the directional
        # noun-plural rule when neither spelling gives evidence of verb use.
        if not (a_progressive or b_progressive or a.endswith("ing") or b.endswith("ing")):
            if wn.synsets(a, pos=wn.NOUN) and wn.synsets(b, pos=wn.NOUN):
                return False
    return True


ARTICLES = {"a", "an", "the"}


def simple_noun_phrase(tokens):
    """Recognize a noun head with optional leading article and prenominal modifiers."""
    has_article = bool(tokens) and tokens[0] in ARTICLES
    words = tokens[1:] if has_article else tokens
    if not words:
        return None
    senses = wn.synsets(words[-1])
    if not senses or not wn.synsets(words[-1], pos=wn.NOUN):
        return None
    if not has_article and senses[0].pos() != wn.NOUN:
        return None
    for modifier in words[:-1]:
        senses = wn.synsets(modifier)
        if not senses or senses[0].pos() not in (wn.ADJ, wn.ADJ_SAT, wn.NOUN):
            return None
    return words


def coordinated_nouns(tokens):
    if tokens.count("and") != 1:
        return None
    split = tokens.index("and")
    left = simple_noun_phrase(tokens[:split])
    right = simple_noun_phrase(tokens[split + 1:])
    if left and right:
        return left, right
    return None


SMALL_COUNTS = dict(zip(
    "one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
    "fifteen sixteen seventeen eighteen nineteen".split(), range(1, 20)
))
TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))


def counted_noun_phrase(tokens):
    """Read a leading positive count followed by a simple noun phrase."""
    if len(tokens) < 2:
        return None
    first, *rest = tokens
    if first.isdecimal() and len(first) < 100:
        count = int(first)
    elif first in SMALL_COUNTS:
        count = SMALL_COUNTS[first]
    else:
        tens, dash, unit = first.partition("-")
        if tens not in TENS:
            return None
        if not dash and rest[0] in SMALL_COUNTS and SMALL_COUNTS[rest[0]] < 10:
            unit = rest.pop(0)
        if (unit or dash) and not 1 <= SMALL_COUNTS.get(unit, 0) <= 9:
            return None
        count = TENS[tens] + SMALL_COUNTS.get(unit, 0)
    if not count or not rest or any(
        word in SMALL_COUNTS or word in TENS or word in {"zero", "hundred", "thousand", "million", "billion", "trillion"}
        for word in rest
    ):
        return None
    if rest[0] in ARTICLES or not simple_noun_phrase(rest):
        return None
    return count, rest


def count_prediction(premise, hypothesis):
    left = counted_noun_phrase(premise)
    right = counted_noun_phrase(hypothesis)
    if left is None or right is None:
        return None
    n, left_words = left
    m, right_words = right
    if left_words[:-1] != right_words[:-1]:
        return None
    if left_words[-1] != right_words[-1]:
        if 1 not in (n, m) or n == m:
            return None
        singular, plural = (left_words[-1], right_words[-1]) if n == 1 else (right_words[-1], left_words[-1])
        if singular not in wn._morphy(plural, wn.NOUN):
            return None
    if n == m:
        return "EQUIVALENCE"
    return "FORWARD_ENTAILMENT" if n > m else "BACKWARD_ENTAILMENT"


def predict(premise, hypothesis, *, stage="progressive"):
    """Predict with the selected cumulative baseline stage."""
    premise_tokens = nltk.word_tokenize(premise.casefold(), preserve_line=True)
    hypothesis_tokens = nltk.word_tokenize(hypothesis.casefold(), preserve_line=True)

    if stage == "counts":
        label = count_prediction(premise_tokens, hypothesis_tokens)
        if label is not None:
            return label
        stage = "coordination"

    if stage == "coordination":
        premise_pair = coordinated_nouns(premise_tokens)
        hypothesis_pair = coordinated_nouns(hypothesis_tokens)
        if premise_pair and hypothesis_pair == premise_pair[::-1]:
            return "EQUIVALENCE"

    if stage in ("articles", "verbs", "progressive", "coordination"):
        premise_tokens = [token for token in premise_tokens if token not in ARTICLES]
        hypothesis_tokens = [token for token in hypothesis_tokens if token not in ARTICLES]
        if not premise_tokens or not hypothesis_tokens:
            return "NEGATIVE_OTHER"

    if stage in ("verbs", "progressive", "coordination"):
        if same_verb_phrase(premise_tokens, hypothesis_tokens):
            return "EQUIVALENCE"
        if stage in ("progressive", "coordination") and same_verb_phrase(premise_tokens, hypothesis_tokens, progressive=True):
            return "EQUIVALENCE"

    if stage in ("multiword", "articles", "verbs", "progressive", "coordination"):
        forward = entails_with_multiwords(premise_tokens, hypothesis_tokens)
        backward = entails_with_multiwords(hypothesis_tokens, premise_tokens)
    else:
        matchers = {
            "original": token_entails,
            "synonyms": matches_with_synonyms,
            "plurals": matches_with_plurals,
        }
        if stage not in matchers:
            raise ValueError(f"Unknown combined baseline stage: {stage}")
        forward = is_subsequence(hypothesis_tokens, premise_tokens, matchers[stage])
        backward = is_subsequence(premise_tokens, hypothesis_tokens, matchers[stage])
    if forward and backward:
        return "EQUIVALENCE"
    if forward:
        return "FORWARD_ENTAILMENT"
    if backward:
        return "BACKWARD_ENTAILMENT"
    return "NEGATIVE_OTHER"
