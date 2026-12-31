"""Binary Search: look at the middle, discard half each time.

The list must be sorted. Speed: O(log n).
"""

import bisect


def binary_search(numbers, target):
    """Return the index of target, or -1 if not found."""
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def main():
    scores = [10, 20, 30, 40, 50, 60, 70, 80]
    print(binary_search(scores, 60))  # 5
    print(binary_search(scores, 35))  # -1 (not found)

    # Built-in way used in real work.
    pos = bisect.bisect_left(scores, 60)
    print(pos)                  # 5
    print(scores[pos] == 60)    # True


if __name__ == "__main__":
    main()
