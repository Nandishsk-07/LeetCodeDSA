class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i = 0
        n = len(s)
        for w in words:
            w_len = len(w)
            if i + w_len > n or s[i:i + w_len] != w:
                return False
            i += w_len
            if i == n:
                return True
        return False
        