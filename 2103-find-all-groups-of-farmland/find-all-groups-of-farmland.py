class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m, n = len(land), len(land[0])
        result = []
        for r1 in xrange(m):
            for c1 in xrange(n):
                if land[r1][c1] == 1 and (r1 == 0 or land[r1 - 1][c1] == 0) and (c1 == 0 or land[r1][c1 - 1] == 0):
                    r2, c2 = r1, c1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1
                    result.append([r1, c1, r2, c2])
        return result
        