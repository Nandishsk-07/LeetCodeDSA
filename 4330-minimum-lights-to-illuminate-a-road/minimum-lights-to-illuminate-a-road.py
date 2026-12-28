class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
        active = 0
        covered_until = -1
        added = 0
        for i in xrange(n):
            active += diff[i]
            if active == 0 and i > covered_until:
                added += 1
                covered_until = i + 2
        return added
        