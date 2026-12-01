'''
Input: an array of integers cost where cost[i] = cost of taking step from ith position.
Output: minimum cost to reach the top of the staircase at len(cost)

Approach: Recusion + DP with a top-down approach. We can visually see this problem as a decision tree that it will start at the top and we can either go to 0 or 1, and from 0 or 1, we can go to either (1, 2) from 0, or (2, 3) from 1. We use DP with memoization so whenever we reach a path we already know the answer (in this case, 2), we don't have to calculate it.

                         start
                  /                 \
              0 (10)                1 (15)
            /        \             /       \
        1 (15)      2 (20)      2 (20)     top
        /    \       /   \       /   \
    2 (20)   top   top   top   top   top
    /   \
  top   top

Plan:
def minCostClimbingStairs
    declare and init a mem = [-1] * len(cost)
    return min(dfs(0), dfs(1))

def dfs(takes mem and i):
    if i >= len(cost):
        return 0
    if memo[i] != -1
        return memo[i]

    memo[i] = cost[i] + min(dfs(i + 1), dfs(i + 2))
    return memo[i]

Time complexity: O(n) where n is the len of costs
Space complexity: O(n), even though we can optimize space in order to be O(1) by reusing costs
'''
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = [-1] * len(cost)
        return min(self.dfs(memo, cost, 0), self.dfs(memo, cost, 1))

    def dfs(self, memo, cost, i):
        if i >= len(cost):
            return 0
        if memo[i] != -1:
            return memo[i]

        memo[i] = cost[i] + min(self.dfs(memo, cost, i + 1), self.dfs(memo, cost, i + 2))
        return memo[i]
        