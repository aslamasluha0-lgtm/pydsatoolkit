# =====================================================================
# Binary Search using ITERATION (loop)
# =====================================================================
#
#   COMPLEXITY ANALYSIS
#   +---------------------+-------------+-------------------------------+
#   | Metric              | Complexity  | Reason                        |
#   +---------------------+-------------+-------------------------------+
#   | Time (best case)    | O(1)        | Target is at the first middle |
#   | Time (average case) | O(log n)    | Range halves on every step    |
#   | Time (worst case)   | O(log n)    | Target absent or in last step |
#   | Space               | O(1)        | Only left, right, m are used  |
#   +---------------------+-------------+-------------------------------+
#
def binarysearch(arr, tar):
    # Start with the full range of the array
    left = 0
    right = len(arr) - 1

    # Keep searching while the range is not empty
    while left <= right:
        # Middle index (written this way to avoid overflow in other languages)
        m = left + (right - left) // 2

        if arr[m] == tar:
            return m              # Found: return the index
        elif arr[m] < tar:
            left = m + 1          # Target is bigger: discard the left half
        else:
            right = m - 1         # Target is smaller: discard the right half

    return -1                     # Range became empty: target not present


print(binarysearch([1, 2, 3, 4, 5, 6, 7, 8], 2))   # Output: 1


# =====================================================================
# Binary Search using RECURSION
# =====================================================================
#
#   COMPLEXITY ANALYSIS
#   +---------------------+-------------+--------------------------------------+
#   | Metric              | Complexity  | Reason                               |
#   +---------------------+-------------+--------------------------------------+
#   | Time (best case)    | O(1)        | Target is at the first middle        |
#   | Time (average case) | O(log n)    | Range halves on every call           |
#   | Time (worst case)   | O(log n)    | Target absent or found at last call  |
#   | Space               | O(log n)    | Call stack: up to log2(n) frames     |
#   +---------------------+-------------+--------------------------------------+
#
def binarysearchrec(arr, tar, left=0, right=None):
    # On the first call, right is None, so set it to the last index
    if right is None:
        right = len(arr) - 1

    # Base case: empty range means the target is not in the array
    if left > right:
        return -1

    # Middle index of the current range
    m = left + (right - left) // 2

    if arr[m] == tar:
        return m                                         # Found: return the index
    elif arr[m] < tar:
        return binarysearchrec(arr, tar, m + 1, right)   # Search the right half
    else:
        return binarysearchrec(arr, tar, left, m - 1)    # Search the left half


print(binarysearchrec([1, 2, 3, 4, 5, 6, 7, 8], 5))  # Output: 4


# =====================================================================
# COMPARISON: ITERATIVE vs RECURSIVE
# =====================================================================
#
#   +----------------------+------------------+--------------------------+
#   | Aspect               | Iterative        | Recursive                |
#   +----------------------+------------------+--------------------------+
#   | Time (best)          | O(1)             | O(1)                     |
#   | Time (average)       | O(log n)         | O(log n)                 |
#   | Time (worst)         | O(log n)         | O(log n)                 |
#   | Space                | O(1)             | O(log n)                 |
#   | Extra memory used by | 3 variables      | Call stack frames        |
#   | Call overhead        | None             | Yes (slightly slower)    |
#   | Recursion limit risk | None             | Practically none         |
#   +----------------------+------------------+--------------------------+
#
#   Time is the same: both halve the range each step.
#   Space differs: the loop reuses variables, while recursion keeps one
#   stack frame per pending call (n = 1,000,000 needs only about 20 frames).
#
#   Prefer ITERATIVE for production code; use RECURSIVE to learn the idea.