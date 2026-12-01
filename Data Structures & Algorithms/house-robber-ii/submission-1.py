'''
Input: an array nums, where nums[i] represents the amount of money the ith house has. The houses are in a circle, so the first house and the last house are adjacent
Output: the maximum amount of money you can rob without alerting the police (they get alerted if you rob two adjacent houses)

Approach: Recursion + DP, with a top-down approach using memoization. dfs(i, flag) returns the most money we can get if we rob house i and keep going from there. flag is True when we started at house 0, which means we are not allowed to rob the last house.
                        start
                  /                 \                    \
              0 (1)                1 (1)                2 (3)
            /        \             /       \            /    \
        2 (3)        x        3 (3)     top          top   top
        /    \                   /   \
     top   top                top   top
* The tree is for nums = [1, 1, 3, 3]. Each node is index (value), and top means we went past the last house, so we return 0. The x means that branch is not allowed: it is house 3, the last house, and we started at house 0 (flag is True), so we return 0 there.
* After robbing house i we have to skip i + 1, so the next house we rob is either i + 2 or i + 3. We never need to jump to i + 4 or further, because then we could also rob i + 2 on the way for free.
* For the start we have 3 options. If we rob house 0, we call dfs(0, True). If we skip house 0, the first house we rob is either 1 or 2, so we call dfs(1, False) and dfs(2, False). Then we take the max of the three. In House Robber I, starting at 2 meant skipping house 0 for nothing, but here skipping house 0 is what lets us rob the last house.
* As you can tell from the decision tree, house 3 shows up under both flags with different answers: it is the x under 0 (1), and it is 3 (3) under 1 (1). That is why memo has 2 rows, one per flag, so the answers do not get mixed up. Each index and flag pair only gets solved once.
* memo starts at -1 and not 0, because 0 can be a real answer (a house can have 0 money).
* The extra step that we need to make compared to House Robber I is to add a flag. In case we start from index 0, we must traverse from 0 to len(nums) - 2 instead, so the new base case returns 0 when flag is True and i is the last index.
* If there is only one house, it is the first and the last house at the same time, so the flag would block it. That is why we return nums[0] right away in that case.

Plan:
def rob:
    if len(nums) == 1:
        return nums[0]
    memo = [[-1] * len(nums) for _ in range(2)], where row 0 is for flag False and row 1 is for flag True
    call dfs using memo and nums, with i = 0 and flag, i = 1 and not flag, and i = 2 and not flag, and return the max of the three

def dfs(i, flag):
    if flag and i == len(nums) - 1:
        return 0
    if i >= len(nums):
        return 0
    if memo[flag][i] != -1:
        return memo[flag][i]

    memo[flag][i] = nums[i] + max(dfs(i + 2, flag), dfs(i + 3, flag))
    return memo[flag][i]

Time complexity: O(n), since we use a DP approach with memoization, that way we solve each subproblem of the main problem at most once, and each one is O(1) work. There are at most 2 * n subproblems (each index with each flag), which is still O(n)
Space complexity: O(n) for the memoization array (2 rows of size n), plus O(n) for the recursion stack, since it can go about n / 2 calls deep
'''

class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        self.nums = nums
        self.memo = [[-1] * len(nums) for _ in range(2)]   # row 0 = flag False, row 1 = flag True
        return max(self.dfs(0, True), self.dfs(1, False), self.dfs(2, False))

    def dfs(self, i, flag):
        if flag and i == len(self.nums) - 1: # new base case
            return 0
        if i >= len(self.nums):
            return 0
        if self.memo[flag][i] != -1:
            return self.memo[flag][i]

        self.memo[flag][i] = self.nums[i] + max(self.dfs(i + 2, flag), self.dfs(i + 3, flag))
        return self.memo[flag][i]