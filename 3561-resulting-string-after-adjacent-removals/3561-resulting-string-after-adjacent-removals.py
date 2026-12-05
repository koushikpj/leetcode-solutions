class Solution:
    def resultingString(self, s):
        stack = []
        for i in range(len(s)):
            if i==0:
                stack.append(s[i])
                continue 
            else:
                if len(stack)==0:
                    stack.append(s[i])
                    continue 
                else:
                    val = abs(ord(s[i])-ord(stack[-1]))
                    if val==1 or val==25:stack.pop(-1)
                    else:stack.append(s[i]) 
        if len(stack)==0:return "" 
        else:return "".join(stack)