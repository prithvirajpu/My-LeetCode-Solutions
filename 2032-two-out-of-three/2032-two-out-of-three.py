class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        a1=set(nums1)
        a2=set(nums2)
        a3=set(nums3)
        allnums=a1 | a2 | a3
        res=[i for i in allnums if (i in a1) + (i in a2) + ( i in a3)>=2]
        return res