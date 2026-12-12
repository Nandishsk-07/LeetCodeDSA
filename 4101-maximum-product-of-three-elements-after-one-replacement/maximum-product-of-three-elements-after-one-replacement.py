class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = 0
        max2 = 0
        for x in nums:
            ax = abs(x)
            if ax >= max1:
                max2 = max1
                max1 = ax
            elif ax > max2:
                max2 = ax
        return 100000 * max1 * max2
        