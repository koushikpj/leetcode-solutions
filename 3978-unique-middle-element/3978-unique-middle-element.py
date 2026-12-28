class Solution:
    def isMiddleElementUnique(self, nums):
        if len(nums)==1:return nums.count(nums[-1])==1
        else:return nums.count(nums[len(nums)//2])==1
        