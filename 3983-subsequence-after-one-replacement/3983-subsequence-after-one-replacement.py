class Solution:
    def canMakeSubsequence(self, s, t):
        i = 0
        j = 0
        n = len(s)
        for c in t:
            j = max(j + (j < n and c == s[j]), i + 1)
            i += (i < n and c == s[i])
        return j >= n