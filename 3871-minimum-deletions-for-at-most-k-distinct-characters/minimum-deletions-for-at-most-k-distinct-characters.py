class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freqs = sorted(Counter(s).values())
        if len(freqs) <= k:
            return 0
        return sum(freqs[:len(freqs) - k])
        