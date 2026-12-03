'''
Input: string s
Output: total number of substrings within s that are palindromes

Approach: DP, bottom-up. Use a 2D matrix of True/False, where dp[i][j] is True if s[i : j + 1] is a palindrome, and False otherwise.
* i goes from n - 1 down to 0 because dp[i][j] depends on dp[i + 1][j - 1], so row i + 1 has to be filled before row i.
* If j - i <= 2, the substring is 3 characters or shorter, so once the ends match, the inside is empty or one character and is always a palindrome.

Plan:
n = len(s)
Declare and initialize totalPalindromes = 0
Declare and initialize dp, an n x n 2D matrix, with every value = False

for i in range(n - 1, -1, -1):
    for j in range(i, n):
        if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
            dp[i][j] = True
            totalPalindromes += 1

return totalPalindromes

Time complexity: O(n^2), because the two loops check every (i, j) pair once, and thanks to dp each check is O(1)
Space complexity: O(n^2) for the dp matrix
'''

class Solution:
    def countSubstrings(self, s: str) -> int:
        n, totalPalindromes = len(s), 0
        dp = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    totalPalindromes += 1

        return totalPalindromes


        