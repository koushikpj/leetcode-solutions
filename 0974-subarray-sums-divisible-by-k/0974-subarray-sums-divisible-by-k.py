class Solution:
    def subarraysDivByK(self, nums, k):
        prefix_sum = 0
        hash_table = {0:1}
        result = 0
        for i in range(len(nums)):
            prefix_sum+=nums[i]
            remainder = prefix_sum%k
            if remainder in hash_table:result+=hash_table[remainder]
            hash_table[remainder] = hash_table.get(remainder,0)+1 
        return result

        