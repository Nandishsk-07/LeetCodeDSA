class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x
        def lcm(x, y):
            return (x // gcd(x, y)) * y
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)
        low, high = 1, 2 * 10**9
        while low < high:
            mid = (low + high) // 2
            count = (
                mid // a + mid // b + mid // c - mid // ab - mid // bc - mid // ac + mid // abc
            )
            if count >= n:
                high = mid
            else:
                low = mid + 1
        return low
        