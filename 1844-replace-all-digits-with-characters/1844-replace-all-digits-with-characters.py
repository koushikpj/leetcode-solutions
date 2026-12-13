class Solution:
    def replaceDigits(self, s):
        stack = list() 
        for i in range(len(s)):
            if i%2==0:stack.append(s[i])
            else:stack.append(chr(ord(stack[-1])+int(s[i])))
        return "".join(stack)
        