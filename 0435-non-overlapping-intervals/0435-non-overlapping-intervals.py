class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key = lambda x:x[1])
        previous = 0 
        count = 1 
        for i in range(1,len(intervals)):
            if intervals[i][0]>=intervals[previous][1]:
                previous = i 
                count+=1 
        return len(intervals)-count

  