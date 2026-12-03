'''
Input: string s
Output: the longest palindromic substring of s

Approach: DP, bottom-up using the tabulation approach. When s[i] == s[j], we use the tab, a 2D matrix, to check if the inner substring from s[i + 1] to s[j - 1] is a palindrome.
* tab[i][j] is True if s[i..j] is a palindrome.
* i goes from n - 1 down to 0 because tab[i][j] depends on tab[i + 1][j - 1], so row i + 1 has to be filled before row i.
* If j - i <= 2, the substring is 3 characters or shorter, so once the ends match, the inside is empty or one character and is always a palindrome.

Plan:
declare and initialize n (len of s) and a tab, a 2D matrix of n x n with everything initialized to False
declare and initialize maxLen and initIdx to 0

for i in range n - 1 to 0:
    for j in range i to n:
        if s[i] == s[j] and either the substring is too short (j - i <= 2) or tab[i + 1][j - 1] is True:
            tab[i][j] = True
            if maxLen < (j - i + 1):
                initIdx = i
                maxLen = j - i + 1
return the longest substring using initIdx and maxLen: s[initIdx : initIdx + maxLen]

Time complexity: O(n^2), we check every (i, j) pair once, and since we use DP, each check is O(1) instead of spending an extra O(n) to check the inner substring from i to j
Space complexity: O(n^2) for the tab
'''

class Solution:
    def longestPalindrome(self, s: str) -> str:
        initIdx, maxLen, n = 0, 0, len(s)
        tab = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1 , -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or tab[i + 1][j - 1]):
                    tab[i][j] = True
                    if maxLen < (j - i + 1):
                        initIdx = i
                        maxLen = j - i + 1

        return s[initIdx : initIdx + maxLen]

        