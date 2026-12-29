class Solution:
    def subarraySum(self, nums, k):
        prefix_sum = 0
        hash_table = {0:1}
        result = 0
        for i in range(len(nums)):
            prefix_sum+=nums[i]
            required_sum = prefix_sum-k
            if required_sum in hash_table:result+=hash_table[required_sum]
            hash_table[prefix_sum] = hash_table.get(prefix_sum,0)+1 
        return result
        
        