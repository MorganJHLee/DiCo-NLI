from operator import eq

import nltk

def is_subsequence(shorter, longer, matches=eq):
    """Match every target token in shorter to a distinct source token in order."""
    matched = 0
    for token in longer:
        if matched < len(shorter) and matches(token, shorter[matched]):
            matched += 1
    return matched == len(shorter)

def predict(premise, hypothesis):
    premise_tokens = nltk.word_tokenize(premise, preserve_line=True)
    hypothesis_tokens = nltk.word_tokenize(hypothesis, preserve_line=True)

    if premise_tokens == hypothesis_tokens:
        return "EQUIVALENCE"
    elif is_subsequence(hypothesis_tokens, premise_tokens):
        return "FORWARD_ENTAILMENT"
    elif is_subsequence(premise_tokens, hypothesis_tokens):
        return "BACKWARD_ENTAILMENT"
    else:
        return "NEGATIVE_OTHER" 


if __name__ == "__main__":
    print(predict("wet white dog", "white dog"))
    print(predict("white dog", "wet white dog"))
