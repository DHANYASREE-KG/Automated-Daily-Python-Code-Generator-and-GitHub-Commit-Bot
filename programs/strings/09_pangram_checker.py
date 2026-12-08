"""
Pangram Checker.

A pangram is a sentence containing every letter of the alphabet at least once.
"""

import string


def is_pangram(sentence: str) -> tuple[bool, set[str]]:
    """Return whether the string is a pangram and any missing letters."""
    alphabet = set(string.ascii_lowercase)
    present_letters = set(sentence.lower())
    missing = alphabet - present_letters
    return len(missing) == 0, missing


if __name__ == "__main__":
    print("=== Pangram Checker ===")
    s1 = "The quick brown fox jumps over the lazy dog"
    s2 = "Antigravity automated python runner"

    valid1, _ = is_pangram(s1)
    valid2, missing2 = is_pangram(s2)

    print(f"\"{s1}\" -> Pangram? {valid1}")
    print(f"\"{s2}\" -> Pangram? {valid2} (Missing: {sorted(missing2)})")
