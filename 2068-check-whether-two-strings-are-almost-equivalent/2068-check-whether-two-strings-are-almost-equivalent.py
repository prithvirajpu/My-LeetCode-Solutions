class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        freq1={}
        freq2={}
        for i in word1:
            freq1[i]=freq1.get(i,0)+1
        for i in word2:
            freq2[i]=freq2.get(i,0)+1
        all_data={**freq1,**freq2}
        for i in all_data:
            if abs(freq1.get(i,0)-freq2.get(i,0))>3:
                return False
        return True
                