'''
Input: an array of integers cost, where cost[i] is the cost of taking a step from the ith position
Output: the minimum cost to reach the top of the staircase, at index len(cost)

Approach: recursion + DP with a top-down approach. We can see this problem as a decision tree that starts at the bottom, where we can either begin at step 0 or step 1. From step 0, we can go to 1 or 2, and from step 1, we can go to 2 or 3 (the top). Each node answers the same question: "what's the cheapest way to get from step i to the top?", and that answer only depends on i. We use DP with memoization, so whenever we reach a step we already know the answer for (like 1 and 2 in the tree below), we don't have to calculate it again.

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
def minCostClimbingStairs:
    - declare and initialize memo = [-1] * len(cost)
    - return min(dfs(0), dfs(1))

def dfs(memo, i):
    - if i >= len(cost):
        - return 0
    - if memo[i] != -1:
        - return memo[i]

    - memo[i] = cost[i] + min(dfs(i + 1), dfs(i + 2))
    - return memo[i]

Time complexity: O(n), where n is the length of cost, since each step is computed only once
Space complexity: O(n) for the memo and the recursion stack. We could optimize it to O(1) with a bottom-up approach that reuses the cost array in place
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
        