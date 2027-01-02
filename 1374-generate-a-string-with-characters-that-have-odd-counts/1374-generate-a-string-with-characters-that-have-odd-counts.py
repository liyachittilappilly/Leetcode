class Solution:
    def generateTheString(self, n: int) -> str:
        aa=""
        if n%2!=0:
            for i in range(n):
                aa+="k"
        else:
            for i in range(n-1):
                aa+="k"
            aa+="i"
        return aa
