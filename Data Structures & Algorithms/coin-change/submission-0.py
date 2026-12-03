class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp={0:0}
        def dfs(amount):
            if amount in dp:
                return dp[amount]
            requires=float('inf')
            for i in range(len(coins)):
                if coins[i]<=amount:
                    requires=min(requires,1+dfs(amount-coins[i]))
            dp[amount]=requires
            return dp[amount]
        dfs(amount)
        return dp[amount] if dp[amount]!=float('inf') else -1