class Solution:
    def kthDistinct(self, arr, k):
        d1= {}
        res = list()
        for i in arr:
            if i not in d1:
                d1[i] = 0
                res.append(i) 
        val = 1 
        hash_table = {}
        for i in range(len(res)):
            if arr.count(res[i])==1:
                hash_table[val] = res[i]
                val+=1 
        if k not in hash_table:return ""
        else:return hash_table[k]