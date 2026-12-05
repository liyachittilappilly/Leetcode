class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:

        nums2 = set(nums2)
        common = []

        for a in nums1:
            if a in nums2:
                common.append(a)

        if common:
            return min(common)

        return -1