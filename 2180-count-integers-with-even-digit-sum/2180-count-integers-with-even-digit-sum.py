class Solution:
    def countEven(self, num: int) -> int:
        count = 0

        for i in range(1, num + 1):
            aa = 0

            for a in str(i):
                aa += int(a)

            if aa % 2 == 0:
                count += 1

        return count