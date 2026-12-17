class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)-1):
            left = target - nums[i]
            if left in nums[i+1:]:
                j = nums.index(left)
                return [i, j]