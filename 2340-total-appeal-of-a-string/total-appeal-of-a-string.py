class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last_pos = [-1] * 26
        total = 0
        cur = 0
        base = ord('a')
        for i, ch in enumerate(s):
            idx = ord(ch) - base
            cur += i - last_pos[idx]
            last_pos[idx] = i
            total += cur
        return total
        