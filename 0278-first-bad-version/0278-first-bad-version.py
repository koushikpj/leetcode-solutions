class Solution:
    def firstBadVersion(self, n):
        start = 1 
        end = n
        def BinarySearch(start,end):
            result = 0
            while start<=end:
                mid = start+((end-start)>>1)
                temp = isBadVersion(mid)
                if temp==True:
                    result = mid
                    end = mid-1 
                else:start = mid+1 
            return result 
        answer = BinarySearch(start,end)
        return answer