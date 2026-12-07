'''
Input: an integer array nums
Output: the largest product of any contiguous subarray in nums

Approach: DP, bottom-up, but without a table. Instead of asking "what is the product from i to j," we ask "what is the largest product of a subarray that ends at index i?" A subarray ending at i is either nums[i] by itself, or the best subarray ending at i - 1 extended by nums[i]. So each step only needs the step before it.

The catch is negative numbers. A negative times a negative becomes positive, so the smallest product ending at i - 1 can become the largest one once we multiply it by a negative nums[i]. That's why we track both curMax and curMin at every index.

Example: nums = [-2, 3, -4]
    i = 0: curMax = -2, curMin = -2, res = -2
    i = 1: candidates (3, -2 * 3, -2 * 3) = (3, -6, -6) -> curMax = 3, curMin = -6, res = 3
    i = 2: candidates (-4, 3 * -4, -6 * -4) = (-4, -12, 24) -> curMax = 24, curMin = -12, res = 24

* At i = 2, the answer 24 comes from curMin (-6), not curMax. That's the reason we keep the min around.

Plan:
def maxProduct(nums):
    res, curMax, curMin = nums[0], nums[0], nums[0]

    for i in range(1, len(nums)):
        candidates = (nums[i], curMax * nums[i], curMin * nums[i])
        curMax = max(candidates)
        curMin = min(candidates)
        res = max(res, curMax)

    return res

* We build candidates before updating anything, so curMin uses the old curMax and not the new one.

Time complexity: O(n), we go through nums once and do O(1) work at each index
Space complexity: O(1), we only keep res, curMax, and curMin instead of a dp table
'''

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res, curMax, curMin = nums[0], nums[0], nums[0]

        for i in range(1, len(nums)):
            candidates = (nums[i], curMax * nums[i], curMin * nums[i])
            curMax = max(candidates)
            curMin = min(candidates)
            res = max(res, curMax)

        return res
        