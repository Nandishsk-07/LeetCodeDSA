class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(s * (i + 1) for i, s in enumerate(sorted(score)))
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)
        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0
        for mask in range(full_mask):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            avail = full_mask ^ mask
            while avail:
                lowbit = avail & -avail
                v = lowbit.bit_length() - 1
                if (mask & prereq[v]) == prereq[v]:
                    nxt = mask | lowbit
                    val = cur + score[v] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val
                avail ^= lowbit
        return dp[full_mask]
            

        