class Solution:
    def hardestWorker(self, n, logs):
        d1 = {} 
        temp = 0
        for i in range(len(logs)):
            val = logs[i] 
            curr = val[-1] - temp 
            if curr not in d1:d1[curr] = [val[0]] 
            else:d1[curr].append(val[0]) 
            temp = val[-1] 
        return min(d1[max(d1)])