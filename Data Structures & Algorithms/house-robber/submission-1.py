
'''
Input: nums, where nums[i] represent amount of money the ith house has
Output: maximum amount of money you can rob without alerting the police by robbing two adjacent houses.

Approach: Recursion + DP with top-down approach using memoization.
                        start
                  /                 \
              0 (1)                1 (1)
            /        \             /       \
        2 (3)      3 (3)      3 (3)     top
        /    \       /   \       /   \
     top   top   top   top   top   top

Plan:
def rob:
    memo = [-1] * len(nums)
    call dfs using memo, nums, and i = 0 and i = 1

def dfs:
    if i >= len of nums:
        return 0
    if memo[i] != -1
        return memo[i]

    memo[i] = nums[i] + max(dfs(i + 2), dfs(i + 3))
    return memo[i]

Time complexity: O(n) since we use a DP approach, that way we go to each subproblem of the main problem at most once
Space complexity: O(n) for the memoization array
'''

class Solution:
    def rob(self, nums: List[int]) -> int:
        self.nums = nums
        self.memo = [-1] * len(nums)
        return max(self.dfs(0), self.dfs(1))

    def dfs(self, i):
        if i >= len(self.nums):
            return 0
        if self.memo[i] != -1:
            return self.memo[i]

        self.memo[i] = self.nums[i] + max(self.dfs(i + 2), self.dfs(i + 3))
        return self.memo[i]
    
        