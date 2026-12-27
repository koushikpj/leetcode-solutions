class Solution:
    def shortestToChar(self, s, c):
        stack = list()
        for i in range(len(s)):
            if s[i]==c:stack.append(i)
        idx = -1
        result = list()
        for i in range(len(s)):
            if len(stack)==0:
                result.append(abs(i-idx))
                continue
            if i==stack[0]:
                result.append(0)
                idx = stack.pop(0)
                continue 
            if idx==-1:
                result.append(abs(stack[0]-i))
                continue 
           
            if idx!=-1:
                result.append(min(abs(idx-i),abs(stack[0]-i)))
                continue 
        return result