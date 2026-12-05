'''
Input: a string s
Output: number of ways to decode it

Approach: DP with recursion and memoization, top-down. At every decision level, we either choose one character (left branch) or two characters (right branch), but only if those two characters form a number from 10 to 26. If the current character is "0", it's a dead end, since no letter maps to 0.

                  "1111"
             1 /          \ 11
          "111"            "11"
        1 /   \ 11       1 /  \ 11
      "11"    "1"       "1"    ""
    1 /  \ 11   | 1       | 1
    "1"   ""    ""        ""
     | 1
     ""
* Each node is the part of s we still need to decode. Reaching "" means we found one valid way to decode it.
* The same suffix shows up more than once ("11", "1"), so we save its answer in dp and reuse it instead of solving it again.

PLAN:
def numDecodings(s):
    initialize dp, a hashmap, with dp[len(s)] = 1, since reaching the end of the string counts as 1 way
    save s so dfs can use it
    return dfs(0)

def dfs(i):
    if i is in dp:
        return dp[i]
    if s[i] == "0":
        return 0

    res = dfs(i + 1)   # take one character
    if there is a next character and s[i] + s[i + 1] is between 10 and 26:
        res += dfs(i + 2)   # take two characters

    dp[i] = res
    return res
'''

class Solution:
    def numDecodings(self, s: str) -> int:
        self.dp = {len(s) : 1}
        self.s = s
        return self.dfs(0)

    
    def dfs(self, i):
        if i in self.dp:
            return self.dp[i]
        if self.s[i] == "0":
            return 0

        res = self.dfs(i + 1)
        if i + 1 < len(self.s) and (self.s[i] == "1" or self.s[i] == "2" and self.s[i + 1] in "0123456"):
            res += self.dfs(i + 2)
 
        self.dp[i] = res
        return res
