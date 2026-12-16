import nltk
from nltk.corpus import wordnet as wn


def is_hyponym_of_any(word, target_senses):
    for sense in wn.synsets(word):
        ancestors = sense.closure(lambda current: current.hypernyms())
        if any(ancestor in target_senses for ancestor in ancestors):
            return True
    return False


def entails_by_hyponymy(source_tokens, target_tokens):
    unmatched = set(source_tokens).difference(target_tokens)
    if not unmatched:
        return source_tokens == target_tokens

    target_senses = {sense for token in target_tokens for sense in wn.synsets(token)}
    return all(is_hyponym_of_any(word, target_senses) for word in unmatched)


def predict(premise, hypothesis):
    premise_tokens = nltk.word_tokenize(premise.casefold(), preserve_line=True)
    hypothesis_tokens = nltk.word_tokenize(hypothesis.casefold(), preserve_line=True)

    forward = entails_by_hyponymy(premise_tokens, hypothesis_tokens)
    backward = entails_by_hyponymy(hypothesis_tokens, premise_tokens)
    if forward and backward:
        return "EQUIVALENCE"
    if forward:
        return "FORWARD_ENTAILMENT"
    if backward:
        return "BACKWARD_ENTAILMENT"
    return "NEGATIVE_OTHER"
