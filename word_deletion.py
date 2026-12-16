"""Compatibility entry point for the word-deletion baseline."""

from baselines.word_deletion import is_subsequence, predict

if __name__ == "__main__":
    print(predict("wet white dog", "white dog"))
    print(predict("white dog", "wet white dog"))
