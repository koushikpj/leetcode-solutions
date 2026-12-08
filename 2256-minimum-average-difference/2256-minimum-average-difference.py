class Solution:
    def minimumAverageDifference(self, nums):
        val = list(reversed(nums))
        front = list() 
        back = list()
        temp = 1 
        curr = 0
        for i in range(len(nums)):
            curr+=nums[i]
            front.append(curr//temp)
            temp+=1 
        temp = 0 
        curr = 0
        for i in range(len(val)):
            if i==0:
                back.append(0)
                temp+=val[i]
                curr+=1 
            else:
                back.append(temp//curr)
                temp+=val[i]
                curr+=1 
        back.reverse()
        minimum_avg = float('inf')
        d1 = {} 
        result = []
        for i in range(len(nums)):
            curr = abs(front[i]-back[i])
            d1[i] = curr
            if curr<minimum_avg:minimum_avg = curr 
        for key,value in d1.items():
            if value==minimum_avg:result.append(key)
        return min(result)