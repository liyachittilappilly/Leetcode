class Solution:
    def reverseWords(self, s: str) -> str:
        aa=[]
        ss=s.split(" ")
        for i in range(len(ss)):
            aa.append(ss[i][::-1])
        return " ".join(aa)