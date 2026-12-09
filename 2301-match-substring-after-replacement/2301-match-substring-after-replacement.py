class Solution:
    def matchReplacement(self, s, sub, mappings):
        can_map = [[False] * 128 for i in range(128)]
        for c in range(128):can_map[c][c] = True
        for old, new in mappings:can_map[ord(old)][ord(new)] = True
        n = len(s)
        m =  len(sub)
        for i in range(n - m + 1):
            j = 0
            while j < m and can_map[ord(sub[j])][ord(s[i + j])]:j += 1
            if j == m:return True
        return False