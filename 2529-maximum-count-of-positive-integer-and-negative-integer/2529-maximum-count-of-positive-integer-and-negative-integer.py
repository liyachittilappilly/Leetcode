
class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        countpos = 0
        countneg = 0

        for i in range(len(nums)):
            if nums[i] > 0:
                countpos += 1
            elif nums[i] < 0:
                countneg += 1

        return max(countpos, countneg)
