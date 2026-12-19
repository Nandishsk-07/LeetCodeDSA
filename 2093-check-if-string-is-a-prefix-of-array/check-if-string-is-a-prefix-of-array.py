class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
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
        