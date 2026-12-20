class Solution:
    def subArrayRanges(self, nums):
        result = 0
        for index ,value in enumerate(nums):
            min_value = value 
            max_value = value 
            for i in range(index+1,len(nums)):
                min_value = min(min_value,nums[i])
                max_value = max(max_value,nums[i])
                result+=max_value-min_value 
        return result

        