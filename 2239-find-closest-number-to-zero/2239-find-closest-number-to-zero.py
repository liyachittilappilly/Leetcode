class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        arr = []
        for a in nums:
            arr.append(abs(a))

        minn = min(arr)

        if minn in nums:
            return minn
        else:
            return -minn