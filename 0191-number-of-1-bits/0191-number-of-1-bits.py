class Solution:
    def hammingWeight(self, n: int) -> int:
        num = bin(n)

        count = 0

        for a in num:
            if a == '1':
                count += 1

        return count