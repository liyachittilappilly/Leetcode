class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        
        count = 0
        words = []

        for a in words1:
            if words1.count(a) == 1:
                words.append(a)

        
        for a in words:
            if words2.count(a)==1:
                count+=1
        return count