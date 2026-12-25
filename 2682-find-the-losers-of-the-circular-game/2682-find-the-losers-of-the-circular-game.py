class Solution:
    def circularGameLosers(self, n, k):
        from collections import deque 
        dq = deque([i for i in range(1,n+1)])
        d1 = {}
        for i in range(len(dq)):
            d1[dq[i]] = 0 
        result = list() 
        temp = 1
        while True:
            d1[dq[0]]+=1 
            val = dq[0]
            if d1[val]==2:break 
            else:
                dq.rotate(-(temp*k))
                temp+=1
        for key,value in d1.items():
            if value==0:result.append(key)
        return result