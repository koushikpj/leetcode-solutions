class Solution:
    def characterReplacement(self, s, k): 
        d1= {'A':0,'B':0,'C':0,'D':0,'E':0,'F':0,'G':0,'H':0,'I':0,'J':0,'K':0,'L':0,'M':0,'N':0,'O':0,'P':0,
        'Q':0,'R':0,'S':0,'T':0,'U':0,'V':0,'W':0,'X':0,'Y':0,'Z':0} 
        left = 0
        right = 0
        maxlen = 0 
        result = 0 
        for i in range(len(s)):
            d1[s[i]]+=1 
            if d1[s[i]]>maxlen:maxlen = d1[s[i]]
            while right-left+1-maxlen >k:
                d1[s[left]]-=1 
                left+=1 
            if result<right-left+1:result = right-left+1
            right+=1 
        return result

        