class Solution:
    def evenNumberBitwiseORs(self, nums):
        result = 0
        for i in range(len(nums)):
            if nums[i]%2==0:result|=nums[i] 
        return result
              