class Solution:
    def isBalanced(self, num: str) -> bool:
        sumeven=0
        sumodd=0
        for i in range(len(num)):
            if i%2==0:
                sumeven+=int(num[i])
            else:
                sumodd+=int(num[i])
        return sumeven==sumodd