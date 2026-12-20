class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        def sum_subarray_extremes(is_max):
            total = 0
            stack = []
            for right in xrange(n + 1):
                while stack and (
                    right == n
                    or (nums[stack[-1]] <= nums[right] if is_max else nums[stack[-1]] >= nums[right])
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(right)
            return total
        return sum_subarray_extremes(True) - sum_subarray_extremes(False)
        