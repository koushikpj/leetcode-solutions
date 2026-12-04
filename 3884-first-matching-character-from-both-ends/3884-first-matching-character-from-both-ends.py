class Solution:
    def firstMatchingIndex(self, s):
        val = len(s)
        for i in range(len(s)//2 + 1):
            if s[i]==s[val-i-1]:return i
        return -1


        