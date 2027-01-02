class Solution:
    def secondHighest(self, s):
        d1 = {'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'0':0}
        s1 = set()
        for i in range(len(s)):
            if s[i] in d1:s1.add(d1[s[i]])
        if len(s1)<=1:return -1 
        else: 
            result = list(sorted(s1))
            return result[-2]
        