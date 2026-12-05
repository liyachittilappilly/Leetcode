class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        countnums1 = 0
        countnums2 = 0

        for a in nums1:
            if a in nums2:
                countnums1 += 1

        for b in nums2:
            if b in nums1:
                countnums2 += 1

        return [countnums1, countnums2]