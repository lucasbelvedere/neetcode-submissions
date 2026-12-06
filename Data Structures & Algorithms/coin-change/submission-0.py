'''
Input: integer array coins, that represents coins of different denominations (1 dollar, 5 dollars, etc), int amount that represents target amount money
Output: the fewest number of coins that you need to make up the exact target amount

Approach: DP, iteratively solve the problem bottom-up. The greedy instinct says "take the biggest coin first." In the example with coins = [1, 3, 4], that would make us choose 4, which would lead to the solution 4 + 1 + 1 = 6. However, the most optimal answer is 3 + 3 = 6, using 2 coins.

Think of it in terms of trying every coin as the last coin. Using a dp array, we can do that.
    dp[0] = 0
    dp[1] = 1 
    dp[2] = 1 + dp[1] - use coin 1
    dp[3] = 1
    dp[4] = 1
    dp[5] = 1 + dp[4] - use coin 1
    dp[6] = 1 + dp[3] - use coin 3
    ...
    dp[n] = dp[n - x] + 1, where x is the value of the coin given that gives you the most optimal answer.

Plan:
def coinChange():
    declare and initialize a dp list where dp[0] is 0
    for i in range(1, amount + 1):
        x = -1
        for coin in coins:
            if (coin == i) or (dp[i - coin] < x and dp[i - coin] != -1):
                x = coin
        dp[i] = x
            
    return dp[amount]

Time complexity: O(n)
Space complexity: O(n)
'''

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [0]

        for i in range(1, amount + 1):
            x = -1
            for coin in coins:
                if i - coin >= 0 and dp[i - coin] != -1:
                    if x == -1 or dp[i - coin] < dp[i - x]:
                        x = coin
            dp.append(-1 if x == -1 else 1 + dp[i - x])

        return dp[-1]
        