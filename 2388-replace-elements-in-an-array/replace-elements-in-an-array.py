class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        pos = {val: idx for idx, val in enumerate(nums)}
        for old_val, new_val in operations:
            idx = pos.pop(old_val)
            nums[idx] = new_val
            pos[new_val] = idx
        return nums
        