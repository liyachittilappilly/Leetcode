class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        for a in nums:
            if a!= min(nums) and a!=max(nums):
                return a
        return -1