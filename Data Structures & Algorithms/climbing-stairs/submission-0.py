'''
Input: integer n
Output: the number of distinct ways to reach the top of a staircase with n steps, taking either 1 or 2 steps at a time

Approach: DP with either recursion + memoization, or iteration + tabulation. I chose the second option.

Decision tree for n = 4 (each node is how many steps are left, each branch is taking 1 or 2 steps):

                    4
              /            \
           (1)              (2)
            3                2
         /     \          /     \
       2         1       1       0 ✓
     /   \       |       |
    1     0 ✓    0 ✓     0 ✓
    |
    0 ✓

Every path that reaches 0 is one way to climb, so there are 5 ways.
Notice that the subtree for "2 steps left" shows up twice, and "1 step left" shows up 3 times. That's the repeated work that DP saves us from: we solve each one once and reuse it.

The math: the last move to reach step n is either a 1 step (from step n - 1) or a 2 step (from step n - 2), so:
    ways(n) = ways(n - 1) + ways(n - 2)
    ways(1) = 1, ways(2) = 2, ways(3) = 3, ways(4) = 5, ...

Time complexity: O(n)
Space complexity: O(1), since we only keep the last two values in tab instead of the whole table
'''

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return n

        tab = [1, 1]

        i = 2
        while i <= n:
            temp = tab[0] + tab[1]
            tab[0] = tab[1]
            tab[1] = temp
            i += 1

        return tab[1]