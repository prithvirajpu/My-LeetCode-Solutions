class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr=[]
        # while nums:
        #     one=min(nums)
        #     nums.remove(one)
        #     two=min(nums)
        #     nums.remove(two)
        #     arr.append(two)
        #     arr.append(one)
        # return arr
        nums.sort()
        for i in range(0,len(nums)-1,2):
            arr.append(nums[i+1])
            arr.append(nums[i])
        return arr