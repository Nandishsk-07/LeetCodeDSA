class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in xrange(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
        total_cost = pref_cost[n]
        dp = [10**18] * (n + 1)
        dp[n] = 0
        for i in xrange(n - 1, -1, -1):
            base_penalty = k * (total_cost - pref_cost[i])
            best = 10**18
            for j in xrange(i, n):
                cur = pref_num[j + 1] * (pref_cost[j + 1] - pref_cost[i]) + base_penalty + dp[j + 1]
                if cur < best:
                    best = cur
            dp[i] = best
        return dp[0]
        