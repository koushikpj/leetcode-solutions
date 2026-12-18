class Solution:
    def subarraySum(self, nums, k):
        prefix_sum = 0
        hashmap = {0:1} 
        result = 0 
        for i in nums:
            prefix_sum+=i 
            required_sum = prefix_sum-k 
            if required_sum in hashmap:result+=hashmap[required_sum]
            hashmap[prefix_sum] = hashmap.get(prefix_sum,0)+1 
        return result
        