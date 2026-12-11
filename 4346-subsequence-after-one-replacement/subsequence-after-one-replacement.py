class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n > m:
            return False
        pref = [m + 1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in xrange(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                j += 1
                pref[i + 1] = j
            else:
                break
        if pref[n] <= m:
            return True
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in xrange(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break
        for i in xrange(n):
            if pref[i] < suff[i + 1]:
                return True
        return False
        