class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        nums.sort()
        average=[]
        while len(nums)>0:
            a=nums[0]
            b=nums[-1]
            average.append((a+b)/2)
            nums.remove(a)
            nums.remove(b)
        return len(set(average))