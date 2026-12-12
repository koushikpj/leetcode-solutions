class Solution:
    def maxProduct(self, nums):
        temp1 = 0 
        temp2= 0 
        for i in range(len(nums)):
            if abs(nums[i])>temp1:
                temp2 = temp1 
                temp1 = abs(nums[i]) 
                continue 
            if abs(nums[i])>temp2:temp2 = abs(nums[i]) 
        return (10**5)*(temp1*temp2)
        