class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        for i in range(n - 1, -1, -1):
            base_penalty = k * (total_cost - pref_cost[i])
            best = float('inf')
            for j in range(i, n):
                cur = pref_num[j + 1] * (pref_cost[j + 1]- pref_cost[i]) + base_penalty + dp[j + 1]
                if cur < best:
                    best = cur
            dp[i] = best
        return dp[0]

        