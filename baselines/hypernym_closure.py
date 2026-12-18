from functools import lru_cache

import nltk
from nltk.corpus import wordnet as wn


@lru_cache(maxsize=16384)
def hypernym_ancestors(sense):
    return frozenset(sense.closure(lambda current: current.hypernyms()))


def is_hyponym_of_any(word, target_senses):
    return any(not hypernym_ancestors(sense).isdisjoint(target_senses)
               for sense in wn.synsets(word))


def entails_by_hyponymy(source_tokens, target_tokens):
    """Substitute one word per position, preserving every target requirement."""
    if len(source_tokens) != len(target_tokens):
        return False
    return all(source == target or is_hyponym_of_any(source, wn.synsets(target))
               for source, target in zip(source_tokens, target_tokens))


def legacy_hyponymy(source_tokens, target_tokens):
    unmatched = set(source_tokens).difference(target_tokens)
    if not unmatched:
        return source_tokens == target_tokens

    target_senses = {sense for token in target_tokens for sense in wn.synsets(token)}
    return all(is_hyponym_of_any(word, target_senses) for word in unmatched)


def predict(premise, hypothesis, *, legacy=False):
    premise_tokens = nltk.word_tokenize(premise.casefold(), preserve_line=True)
    hypothesis_tokens = nltk.word_tokenize(hypothesis.casefold(), preserve_line=True)

    entails = legacy_hyponymy if legacy else entails_by_hyponymy
    forward = entails(premise_tokens, hypothesis_tokens)
    backward = entails(hypothesis_tokens, premise_tokens)
    if forward and backward:
        return "EQUIVALENCE"
    if forward:
        return "FORWARD_ENTAILMENT"
    if backward:
        return "BACKWARD_ENTAILMENT"
    return "NEGATIVE_OTHER"
