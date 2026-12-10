class Solution:
    def arrayChange(self, nums, operations):
        result = []
        d1 = {} 
        for i in range(len(nums)):d1[nums[i]] = i 
        for i in range(len(operations)):
            val = operations[i] 
            if val[0] in d1:
                temp = d1[val[0]] 
                del d1[val[0]]
                d1[val[-1]] = temp 
        d2 = {} 
        for key,value in d1.items():
            d2[value] = key 
        for i in range(len(nums)):
            result.append(d2[i])
        return result