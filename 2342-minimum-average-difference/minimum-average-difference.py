class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        min_diff = 10**18
        best_idx = 0
        for i in xrange(n):
            prefix_sum += nums[i]
            left_avg = prefix_sum // (i + 1)
            rem = n - i - 1
            right_avg = (total_sum - prefix_sum) // rem if rem > 0 else 0
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_idx = i
        return best_idx
        