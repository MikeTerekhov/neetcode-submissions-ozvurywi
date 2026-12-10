class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("inf")] * (amount + 1)

        # base case
        # one way to make 0
        dp[0] = 0
        print(dp)

        for i in range(1, amount + 1):
            for c in coins:
                if c <= i:
                    dp[i] = min(dp[i], 1 + dp[i - c])

        if dp[amount] != float("inf"):
            return dp[amount]
        else:
            return -1