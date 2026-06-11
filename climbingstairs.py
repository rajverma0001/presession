def climbStairs(n):
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(3, n+1):
        a, b = b, a + b
    return b

# First thought: Try all possible combinations of 1-step and 2-step moves recursively.
# Brute Force: Recursion — at each stair, branch into taking 1 step or 2 steps.

# Time Complexity: O(2ⁿ) — exponential!
# Better solution? YES — This is essentially Fibonacci. ways(n) = ways(n-1) + ways(n-2). Use Dynamic Programming (bottom-up):

# Time: O(n) | Space: O(1)
# Optimization opportunity: Repeated calculations — the same subproblems are solved over and over in recursion. Memoization or DP eliminates this.