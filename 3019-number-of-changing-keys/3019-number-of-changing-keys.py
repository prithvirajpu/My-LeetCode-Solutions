class Solution:
    def countKeyChanges(self, s: str) -> int:
        res=0
        s=s.lower()
        for i in range(1,len(s)):
            if s[i]!=s[i-1]:
                res+=1
        return res