class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr=[]
        while nums:
            one=min(nums)
            nums.remove(one)
            two=min(nums)
            nums.remove(two)
            arr.append(two)
            arr.append(one)
        return arr