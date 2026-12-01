"""
Sliding Window Maximum.

Finds the maximum value in every window of size k moving across an array.
"""

from collections import deque


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """Find maximum of each window of size k in O(n) time using monotonic deque."""
    if not nums or k <= 0:
        return []

    result = []
    window: deque[int] = deque()  # stores indices

    for i in range(len(nums)):
        # Remove elements outside current window
        while window and window[0] <= i - k:
            window.popleft()

        # Remove smaller elements as they are not useful
        while window and nums[window[-1]] < nums[i]:
            window.pop()

        window.append(i)

        if i >= k - 1:
            result.append(nums[window[0]])

    return result


if __name__ == "__main__":
    print("=== Sliding Window Maximum ===")
    arr = [1, 3, -1, -3, 5, 3, 6, 7]
    window_size = 3
    print(f"Array: {arr}")
    print(f"Window Size: {window_size}")
    print(f"Window Maxima: {max_sliding_window(arr, window_size)}")
