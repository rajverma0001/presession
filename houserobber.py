# Intuition: You can't rob two adjacent houses. At each house, you choose: rob it (add its value + best up to house i-2) or skip it (carry forward best up to i-1).
def rob(nums):
    prev2, prev1 = 0, 0
    for num in nums:
        curr = max(prev1, prev2 + num)
        prev2, prev1 = prev1, curr
    return prev1

# Key insight: Classic DP — optimal substructure. Each decision only depends on the previous two states. O(n) time, O(1) space.