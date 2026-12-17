""" Kadanes algo for circular array max sub array"""
class Solution:
    def maxSubarraySumCircular(self, nums):
        current_max_sum = nums[0] 
        max_sum = nums[0] 
        current_min_sum = nums[0] 
        min_sum = nums[0] 
        for i in range(1,len(nums)):
            current_max_sum = max(nums[i],nums[i]+current_max_sum)
            current_min_sum = min(nums[i],nums[i]+current_min_sum)
            max_sum = max(max_sum,current_max_sum)
            min_sum = min(min_sum,current_min_sum)
        if max_sum<0:return max_sum 
        else:return max(max_sum,sum(nums)-min_sum)


        