"""
Merge Sorted Lists.

Merges two lists that are already sorted into a single sorted list.
"""


def merge_sorted(list1: list[int], list2: list[int]) -> list[int]:
    """Merge two sorted lists in O(n + m) time."""
    merged = []
    i = j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    merged.extend(list1[i:])
    merged.extend(list2[j:])
    return merged


if __name__ == "__main__":
    print("=== Merge Two Sorted Lists ===")
    l1 = [1, 3, 7, 9, 15]
    l2 = [2, 4, 6, 8, 10, 12]
    print(f"List 1: {l1}")
    print(f"List 2: {l2}")
    print(f"Merged: {merge_sorted(l1, l2)}")
