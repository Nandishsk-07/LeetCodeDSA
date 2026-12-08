class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        min_diff = float('inf')
        best_idx = 0
        for i, num in enumerate(nums):
            prefix_sum += num
            left_avg = prefix_sum // (i + 1)
            rem = n - i - 1
            right_avg = (total_sum - prefix_sum) // rem if rem > 0 else 0
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_idx = i
        return best_idx
        