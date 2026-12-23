class Solution:
    def appealSum(self, s):
        hash_table = {}
        current = 0
        result = 0 
        for right in range(len(s)):
            ch = s[right]
            left = hash_table.get(ch,-1)
            current+=right-left
            result+=current 
            hash_table[ch] = right 
        return result
       