"""Phrase matching with deletion, hypernyms, synonyms and noun plurals."""

from collections.abc import Callable
from dataclasses import dataclass, replace
from functools import lru_cache

import nltk
from nltk.corpus import wordnet as wn

from .hypernym_closure import hypernym_ancestors, is_hyponym_of_any
from .word_deletion import is_subsequence


ARTICLES = frozenset({"a", "an", "the"})


# original onward: exact matches and directional WordNet hypernyms underpin the later token matchers.
@lru_cache(maxsize=16384)
def token_entails(source, target):
    if source == target:
        return True
    target_senses = set(wn.synsets(target))
    return bool(target_senses) and is_hyponym_of_any(source, target_senses)


# synonyms onward: literal senses support synonym matching and later identify multiword entries.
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


# plurals onward: allow a source plural to match a target noun base form.
@lru_cache(maxsize=16384)
def matches_with_plurals(source, target):
    if matches_with_synonyms(source, target):
        return True
    # WordNet can give several noun base forms for one spelling, e.g. "axes".
    return target in wn._morphy(source, wn.NOUN)


# multiword onward: keep single-token and WordNet expression readings at each position.
def spans_starting_at(tokens, start, positions=None):
    """Yield the next position and term for each valid span starting here."""
    if positions is None:
        positions = range(len(tokens))
    yield start + 1, tokens[start]
    for size in (2, 3):
        end = start + size
        if end <= len(tokens) and positions[end - 1] == positions[start] + size - 1:
            term = "_".join(tokens[start:end])
            if literal_synsets(term):
                yield end, term


def lexical_spans(tokens, compose, ignored_words):
    # Keep original positions so removing an article cannot turn "to the park"
    # into an infinitive. Surface and multiword analyses remain available.
    # ignored_words is empty at multiword and contains the articles from articles onward.
    positions = [i for i, t in enumerate(tokens) if t not in ignored_words]
    words = [tokens[i] for i in positions]
    spans = [list(spans_starting_at(words, i, positions)) for i in range(len(words))]
    # composed and unordered add verb-sense readings alongside the word and expression readings.
    if compose:
        for i, pos in enumerate(positions):
            word = words[i]
            noun_after_article = pos > 0 and tokens[pos - 1] in ARTICLES and wn.synsets(word, pos=wn.NOUN)
            if not noun_after_article and (word.endswith("ing") or not wn.synsets(word, pos=wn.NOUN)):
                senses = verb_senses(word)
                if senses:
                    spans[i].append((i + 1, senses))
            if i + 1 == len(words) or positions[i + 1] != pos + 1:
                continue
            following = words[i + 1]
            progressive = word in BE_FORMS and following.endswith("ing")
            infinitive = (word == "to" and following in verb_lemmas(following)
                          and not wn.synsets(following, pos=wn.NOUN))
            if progressive or infinitive:
                senses = verb_senses(following)
                if senses:
                    spans[i].append((i + 2, senses))
    return spans


@lru_cache(maxsize=16384)
def verb_senses(token):
    return frozenset(wn.synsets(token, pos=wn.VERB))


@lru_cache(maxsize=16384)
def matches_spans(source, target):
    if isinstance(source, str) and isinstance(target, str):
        return matches_with_plurals(source, target)
    if isinstance(source, str) or isinstance(target, str):
        return False
    # Only composed and unordered generate pairs of verb-sense readings.
    return (not source.isdisjoint(target)
            or any(not hypernym_ancestors(sense).isdisjoint(target) for sense in source))


# unordered only: source spans may be selected in any order, including for counted modifiers.
def covers_target_unordered(source_spans, target_spans):
    """Cover successive target spans with disjoint spans anywhere in the source."""
    candidates = []
    for target_options in target_spans:
        matches = set()
        for start, source_options in enumerate(source_spans):
            for source_end, source_term in source_options:
                for target_end, target_term in target_options:
                    if matches_spans(source_term, target_term):
                        matches.add((target_end, frozenset(range(start, source_end))))
        candidates.append(matches)

    # A path records which target prefix is covered and which source words it used.
    pending = [(0, frozenset())]
    visited = set()
    while pending:
        position, used = pending.pop()
        if position == len(target_spans):
            return True
        if (position, used) in visited:
            continue
        visited.add((position, used))
        for end, words in candidates[position]:
            if used.isdisjoint(words):
                pending.append((end, used | words))
    return False


# multiword through composed: target coverage must preserve source order.
def covers_target_ordered(source_spans, target_spans):
    # At each source position, keep all target prefix lengths matched so far.
    reachable = [set() for _ in range(len(source_spans) + 1)]
    reachable[0].add(0)
    for i in range(len(source_spans)):
        if len(target_spans) in reachable[i]:
            return True
        reachable[i + 1].update(reachable[i])  # Delete this source token.
        for source_end, source_term in source_spans[i]:
            for j in reachable[i]:
                for target_end, target_term in target_spans[j]:
                    if matches_spans(source_term, target_term):
                        reachable[source_end].add(target_end)
    return len(target_spans) in reachable[-1]


# progressive onward: compare whole verb phrases. composed and unordered also use these
# forms and verb lemmas to build individual spans inside longer phrases.
BE_FORMS = {"am", "is", "are", "was", "were", "be", "been", "being"}


@lru_cache(maxsize=16384)
def verb_lemmas(token):
    return frozenset(wn._morphy(token, wn.VERB))


def verb_units(tokens, ignored_words=()):
    """Keep verb particles and modifiers; group adjacent be + V-ing."""
    units = []
    for i, token in enumerate(tokens):
        if token in ignored_words:
            continue
        if (i and tokens[i - 1] in BE_FORMS
                and token.endswith("ing") and verb_lemmas(token)):
            units[-1] = (token, True)
        else:
            units.append((token, False))
    return units


def same_verb_phrase(left, right, ignored_words=()):
    left_units = verb_units(left, ignored_words)
    right_units = verb_units(right, ignored_words)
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


# counts, composed, and unordered: parse the quantity and restrict its scope to the counted noun phrase.
def is_simple_noun_phrase(words):
    """Check for a noun head preceded by zero or more nominal or adjectival modifiers."""
    if not words:
        return False
    senses = wn.synsets(words[-1])
    if not senses or senses[0].pos() != wn.NOUN:
        return False
    for modifier in words[:-1]:
        senses = wn.synsets(modifier)
        if not senses or senses[0].pos() not in (wn.ADJ, wn.ADJ_SAT, wn.NOUN):
            return False
    return True


SMALL_COUNTS = dict(zip(
    "one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
    "fifteen sixteen seventeen eighteen nineteen".split(), range(1, 20)
))
TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))


def counted_noun_phrase(tokens):
    """Read a positive count, its bound, and the optional counted noun phrase."""
    bound = None
    if tokens[:2] in (["at", "least"], ["at", "most"]):
        bound = "lower" if tokens[1] == "least" else "upper"
        tokens = tokens[2:]
    elif tokens[:1] == ["exactly"]:
        bound = "exact"
        tokens = tokens[1:]
    if not tokens:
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
        if not dash and rest and rest[0] in SMALL_COUNTS and SMALL_COUNTS[rest[0]] < 10:
            unit = rest.pop(0)
        if (unit or dash) and not 1 <= SMALL_COUNTS.get(unit, 0) <= 9:
            return None
        count = TENS[tens] + SMALL_COUNTS.get(unit, 0)
    if not count or requires_scope_analysis(rest) or any(
        word.isdecimal() or word in SMALL_COUNTS or word in TENS or word in {"zero", "hundred", "thousand", "million", "billion", "trillion"}
        for word in rest
    ):
        return None
    if not rest and bound is None:
        return None
    if rest and (rest[0] in ARTICLES or not is_simple_noun_phrase(rest)):
        return None
    return bound or "lower", count, rest


def counted_noun_entails(source, target, rules):
    if not source or not target:
        return source == target
    # Compare heads as nouns. WordNet resolves inflection, including children/child.
    source_senses = wn.synsets(source[-1], pos=wn.NOUN)
    target_senses = set(wn.synsets(target[-1], pos=wn.NOUN))
    if target_senses.isdisjoint(source_senses) and all(
        hypernym_ancestors(sense).isdisjoint(target_senses) for sense in source_senses
    ):
        return False
    # counts and composed match modifiers in order. unordered allows reordering here too.
    source_modifiers = lexical_spans(source[:-1], rules.compose, rules.ignored_words)
    target_modifiers = lexical_spans(target[:-1], rules.compose, rules.ignored_words)
    covers = covers_target_unordered if rules.unordered else covers_target_ordered
    return covers(source_modifiers, target_modifiers)


def count_prediction(premise, hypothesis, rules):
    left = counted_noun_phrase(premise)
    right = counted_noun_phrase(hypothesis)
    if left is None or right is None:
        return None
    bound, n, left_words = left
    other_bound, m, right_words = right
    if bound != other_bound:
        return "NEGATIVE_OTHER"
    left_entails = counted_noun_entails(left_words, right_words, rules)
    right_entails = counted_noun_entails(right_words, left_words, rules)
    if bound == "lower":
        return relation_label(n >= m and left_entails, m >= n and right_entails)
    if bound == "upper":
        return relation_label(n <= m and right_entails, m <= n and left_entails)
    return "EQUIVALENCE" if n == m and left_entails and right_entails else "NEGATIVE_OTHER"


@dataclass(frozen=True)
class Stage:
    token_matcher: Callable[[str, str], bool] | None = None
    ignored_words: frozenset[str] = frozenset()
    progressive: bool = False
    counts: bool = False
    compose: bool = False
    unordered: bool = False


# Each replace() inherits the preceding stage’s rules. MULTIWORD selects span matching
# by leaving token_matcher unset. String spans still use the cumulative plurals matcher.
MULTIWORD = Stage()
ARTICLES_STAGE = replace(MULTIWORD, ignored_words=ARTICLES)
PROGRESSIVE = replace(ARTICLES_STAGE, progressive=True)
COUNTS = replace(PROGRESSIVE, counts=True)
COMPOSED = replace(COUNTS, compose=True)
UNORDERED = replace(COMPOSED, unordered=True)
STAGES = {
    "original": Stage(token_matcher=token_entails),
    "synonyms": Stage(token_matcher=matches_with_synonyms),
    "plurals": Stage(token_matcher=matches_with_plurals),
    "multiword": MULTIWORD,
    "articles": ARTICLES_STAGE,
    "progressive": PROGRESSIVE,
    "counts": COUNTS,
    "composed": COMPOSED,
    "unordered": UNORDERED,
}


# Shared across stages: convert the two directional coverage results into one label.
def relation_label(forward, backward):
    if forward and backward:
        return "EQUIVALENCE"
    if forward:
        return "FORWARD_ENTAILMENT"
    if backward:
        return "BACKWARD_ENTAILMENT"
    return "NEGATIVE_OTHER"


def compare_phrases(left, right, rules):
    ignored_words = rules.ignored_words
    # original, synonyms, and plurals use ordered token subsequences directly.
    if rules.token_matcher:
        forward = is_subsequence(right, left, rules.token_matcher)
        backward = is_subsequence(left, right, rules.token_matcher)
        return relation_label(forward, backward)
    # articles onward: removing articles can leave an empty phrase.
    if ignored_words and (ignored_words.issuperset(left) or ignored_words.issuperset(right)):
        return "NEGATIVE_OTHER"
    # progressive onward: a whole-phrase verb match settles equivalence immediately.
    if rules.progressive and same_verb_phrase(left, right, ignored_words):
        return "EQUIVALENCE"

    # multiword onward: build spans once per side, then test coverage in both directions.
    left_spans = lexical_spans(left, rules.compose, ignored_words)
    right_spans = lexical_spans(right, rules.compose, ignored_words)
    covers = covers_target_unordered if rules.unordered else covers_target_ordered
    return relation_label(covers(left_spans, right_spans), covers(right_spans, left_spans))


# Deletion and lexical generalization assume an upward-entailing context.
# Require literal agreement for scope outside the supported count constructions.
SCOPE_WORDS = {"no", "not", "n't", "never", "neither", "nor", "without", "exactly",
               "only", "few", "fewer", "less", "every", "all", "each"}
SCOPE_PAIRS = {("at", "most"), ("at", "least"), ("more", "than"), ("up", "to")}


def requires_scope_analysis(tokens):
    return (any(word in SCOPE_WORDS for word in tokens)
            or any(pair in SCOPE_PAIRS for pair in zip(tokens, tokens[1:])))


def predict(premise, hypothesis, *, stage="unordered"):
    """Run a named cumulative stage. The default is the full unordered baseline."""
    if stage not in STAGES:
        raise ValueError(f"Unknown combined baseline stage: {stage}")
    rules = STAGES[stage]
    left = nltk.word_tokenize(premise.casefold(), preserve_line=True)
    right = nltk.word_tokenize(hypothesis.casefold(), preserve_line=True)
    # counts onward: resolve supported numeric bounds before the shared scope guard.
    if rules.counts:
        label = count_prediction(left, right, rules)
        if label is not None:
            return label
    # All stages guard remaining scoped phrases before allowing deletion or lexical generalization.
    if requires_scope_analysis(left) or requires_scope_analysis(right):
        return "EQUIVALENCE" if left == right else "NEGATIVE_OTHER"
    return compare_phrases(left, right, rules)
