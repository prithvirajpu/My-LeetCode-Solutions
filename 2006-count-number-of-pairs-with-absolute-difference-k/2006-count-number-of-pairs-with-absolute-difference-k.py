class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        res=0
        for  i in range(len(nums)-1):
            for j in range(i+1,len(nums)):
                if abs(nums[j]-nums[i])==k:
                    res+=1
                
        print(res)
        return res
