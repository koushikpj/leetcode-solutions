class Solution:
    def insert(self, intervals, newInterval):
        intervals.append(newInterval)
        val = self.merge(intervals) 
        return val
    def merge(self, intervals):
        intervals.sort()
        stack = list()
        for i in range(len(intervals)):
            if i==0:stack.append(intervals[i])
            else:
                temp = stack[-1]
                val = intervals[i] 
                if val[0]<=temp[-1]:
                    stack.pop(-1)
                    l1 = [min(temp[0],val[0]),max(val[-1],temp[-1])] 
                    stack.append(l1) 
                    continue 
                else:stack.append(val)
        return stack
        