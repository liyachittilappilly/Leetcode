class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        aa=[]
        for a in nums:
            if a not in aa:
                aa.append(a)
        aa.sort()
        if len(aa)>=3:
            return aa[-3]
        else:
            return max(nums)