'''
Input: an array nums, where nums[i] represents the amount of money the ith house has
Output: the maximum amount of money you can rob without alerting the police (they get alerted if you rob two adjacent houses)

Approach: Recursion + DP, with a top-down approach using memoization. dfs(i) returns the most money we can get if we rob house i and keep going from there.
                        start
                  /                 \
              0 (1)                1 (1)
            /        \             /       \
        2 (3)      3 (3)      3 (3)     top
        /    \       /   \       /   \
     top   top   top   top   top   top
* The tree is for nums = [1, 1, 3, 3]. Each node is index (value), and top means we went past the last house, so we return 0.
* After robbing house i we have to skip i + 1, so the next house we rob is either i + 2 or i + 3. We never need to jump to i + 4 or further, because then we could also rob i + 2 on the way for free. Same thing for the start: the first house we rob is either 0 or 1, so we call dfs on both and take the max.
* As you can tell from the decision tree, 3 (3) shows up twice. That is why we memoize, so each index only gets solved once.
* memo starts at -1 and not 0, because 0 can be a real answer (a house can have 0 money).

Plan:
def rob:
    memo = [-1] * len(nums)
    call dfs using memo and nums, with i = 0 and i = 1, and return the max of the two

def dfs(i):
    if i >= len(nums):
        return 0
    if memo[i] != -1:
        return memo[i]

    memo[i] = nums[i] + max(dfs(i + 2), dfs(i + 3))
    return memo[i]

Time complexity: O(n), since we use a DP approach with memoization, that way we solve each subproblem of the main problem at most once, and each one is O(1) work
Space complexity: O(n) for the memoization array, plus O(n) for the recursion stack, since it can go about n / 2 calls deep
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
    
        