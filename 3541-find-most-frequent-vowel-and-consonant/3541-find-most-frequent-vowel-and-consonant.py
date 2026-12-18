class Solution:
    def maxFreqSum(self, s):
        d1 = {'a':0,'e':0,'i':0,'o':0,'u':0}
        d2 = {}
        for i in range(len(s)):
            if s[i] in d1:
                d1[s[i]]+=1 
                continue 
            else:
                if s[i] not in d2:
                    d2[s[i]] = 1 
                else:d2[s[i]]+=1 
        vowel_count = 0
        consonant_count = 0 
        for key,value in d1.items():
            if value>vowel_count:vowel_count = value 
        for key,value in d2.items():
            if value>consonant_count:consonant_count = value 
        return vowel_count+consonant_count
        