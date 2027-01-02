class Solution:
    def maxDepth(self, s: str) -> int:
        ss=0
        maximum=0
        for a in s:
            if a=="(":
                ss+=1
                if ss>maximum:
                    maximum=ss
            elif a==")":
                ss-=1
        return maximum
            