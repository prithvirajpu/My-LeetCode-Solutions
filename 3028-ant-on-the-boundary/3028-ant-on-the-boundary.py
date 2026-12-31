class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        res=0
        boundary=0
        for i in nums:
            res+=i
            if res==0:
                boundary+=1
        return boundary if boundary else 0