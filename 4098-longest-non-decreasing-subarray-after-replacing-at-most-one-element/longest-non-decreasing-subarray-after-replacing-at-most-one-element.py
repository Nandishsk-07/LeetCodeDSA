class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n
        left = [1] * n
        for i in xrange(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
        right = [1] * n
        for i in xrange(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        ans = max(left)
        ans = max(ans, 1 + right[1], left[n - 2] + 1)
        for i in xrange(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
            else:
                ans = max(ans, left[i - 1] + 1, 1 + right[i + 1])
        return ans
        