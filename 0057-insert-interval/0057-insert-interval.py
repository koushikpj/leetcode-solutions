class Solution:
    def insert(self, intervals, newInterval):
        intervals.append(newInterval)
        result = self.merge(intervals)
        return result
    def merge(self,intervals):
        stack = list()
        intervals.sort() 
        stack.append(intervals[0])
        for i in range(1,len(intervals)):
            temp = stack[-1]
            val = intervals[i] 
            if val[0]<=temp[-1]:
                stack.pop(-1)
                stack.append([min(temp[0],val[0]),max(temp[-1],val[-1])])
                continue 
            else:stack.append(val) 
        return stack
      
        