"""
Sentence Word Reverser.

Reverses word sequence while cleaning multiple contiguous spaces.
"""


def reverse_words(sentence: str) -> str:
    """Reverse order of words in a string."""
    words = sentence.strip().split()
    return " ".join(reversed(words))


if __name__ == "__main__":
    print("=== Word Reverser ===")
    phrase = "The quick brown fox jumps over the lazy dog"
    print(f"Original: {phrase}")
    print(f"Reversed: {reverse_words(phrase)}")
