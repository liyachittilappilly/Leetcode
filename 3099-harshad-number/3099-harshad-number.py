class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        sum=0
        for a in str(x):
            sum+=int(a)
        if x%sum==0:
            return sum
        else:
            return -1