"""
Valid Parentheses Validator.

Given a string containing '(', ')', '{', '}', '[' and ']',
determines if the input string is valid.
"""


def is_valid_parentheses(s: str) -> bool:
    """Validate properly closed and nested brackets in O(n) time."""
    bracket_map = {")": "(", "}": "{", "]": "["}
    stack = []

    for char in s:
        if char in bracket_map.values():
            stack.append(char)
        elif char in bracket_map:
            if not stack or stack[-1] != bracket_map[char]:
                return False
            stack.pop()

    return len(stack) == 0


if __name__ == "__main__":
    print("=== Valid Parentheses Checker ===")
    test_cases = ["()", "()[]{}", "(]", "([)]", "{[]}"]
    for exp in test_cases:
        print(f"Expression: {exp:8s} -> Valid? {is_valid_parentheses(exp)}")
