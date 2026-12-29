class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        visit = defaultdict(int)
        def dfs(amount):
            if amount == 0:
                return 0
            if amount < 0:
                return math.inf
            if amount in visit:
                return visit[amount]
            res = math.inf
            for c in coins:
                res = min(res, dfs(amount-c))
            visit[amount] = 1 + res
            return visit[amount]    
        ans =  dfs(amount)
        return ans if ans != math.inf else -1 
            
        