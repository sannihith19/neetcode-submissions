class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = {}
        for i, num in enumerate(nums):
            for j in pairs:
                if num == target - nums[j]:
                    return [j, i]
            pairs[i] = num