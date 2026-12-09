class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        n, m = len(s), len(sub)
        if m > n:
            return False
        can_replace = [[False] * 128 for _ in xrange(128)]
        for c in xrange(128):
            can_replace[c][c] = True
        for old_ch, new_ch in mappings:
            can_replace[ord(old_ch)][ord(new_ch)] = True
        s_codes = [ord(ch) for ch in s]
        sub_codes = [ord(ch) for ch in sub]
        for i in xrange(n - m + 1):
            matched = True
            for j in xrange(m):
                if not can_replace[sub_codes[j]][s_codes[i + j]]:
                    matched = False
                    break
            if matched:
                return True
        return False
        