def lengthOfLongestSubstring(s):
    seen = set()
    left = 0
    max_len = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, right - left + 1)
    return max_len

# First thought: Generate all substrings and check each one for duplicates.
# Brute Force: Three nested loops — generate every substring, check if it has all unique characters.
# Time Complexity: O(n³)
# Better solution? YES — Sliding Window with a HashSet. Use two pointers (left, right). Expand right; if a duplicate is found, shrink from left until the duplicate is removed.

# Time: O(n) | Space: O(min(n, alphabet_size))
# Optimization opportunity: Extra loops + repeated work — the sliding window avoids rechecking characters.