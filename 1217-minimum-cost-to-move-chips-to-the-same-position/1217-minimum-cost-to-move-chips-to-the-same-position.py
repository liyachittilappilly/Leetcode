class Solution:
    def minCostToMoveChips(self, position: list[int]) -> int:
        counteven=0
        countodd=0
        for i in range(len(position)):
            if position[i]%2==0:
                counteven+=1
            else:
                countodd+=1
        return min(counteven,countodd)