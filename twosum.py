def twoSum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i


# First thought: Check every pair of numbers to see if they add up to the target.
# Brute Force: Two nested loops — for each element, check every other element after it.

# Time Complexity: O(n²)
# Better solution? YES — Use a HashMap. As you iterate, store each number and its index. For each new number, check if target - num already exists in the map.
# python
# Time: O(n) | Space: O(n)
# Optimization opportunity: Repeated searches — instead of searching the whole array each time, a hashmap gives O(1) lookup.