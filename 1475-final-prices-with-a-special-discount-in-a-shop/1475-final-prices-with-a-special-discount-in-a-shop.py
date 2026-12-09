class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        aa=[]
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                if prices[i]>=prices[j]:
                    aa.append(prices[i]-prices[j])
                    break
            else:
                aa.append(prices[i])
        return aa