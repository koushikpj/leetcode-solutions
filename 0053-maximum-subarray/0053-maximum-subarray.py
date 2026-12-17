"""Kadanes Algorithmn to find maximum sub subarray"""
class Solution:
    def maxSubArray(self, nums):
        maximum_sum_till_now = nums[0] 
        current_sum_till_now = nums[0] 
        for i in range(1,len(nums)):
            current_sum_till_now = max(nums[i] , current_sum_till_now+nums[i]) 
            maximum_sum_till_now = max(current_sum_till_now ,maximum_sum_till_now) 
        return maximum_sum_till_now

       