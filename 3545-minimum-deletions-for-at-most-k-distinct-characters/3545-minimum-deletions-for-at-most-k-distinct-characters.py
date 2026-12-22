class Solution:
    def minDeletion(self, s, k):
        d1 = {}
        s1 = set()
        for i in range(len(s)):
            if s[i] not in d1:
                d1[s[i]] = 1
                s1.add(s[i])
            else:d1[s[i]]+=1 
        if len(s1)<=k:return 0 
        deletions_needed = len(s1)-k 
        temp = list() 
        for key,value in d1.items():temp.append(value)
        temp.sort() 
        result = 0
        for i in range(len(temp)):
            if deletions_needed==0:break 
            else:
                result+=temp[i]
                deletions_needed-=1 
        return result