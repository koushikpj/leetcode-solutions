class Solution:
    def frequencySort(self, s):
        d1 = {}
        d2 = {} 
        for i in range(len(s)):
            val = s[i]
            if val not in d1:
                d1[val] = 1
                d2[val] = s[i] 
            else:
                d1[val]+=1 
                temp = d2[val] 
                temp = temp+s[i] 
                d2[val] = temp
        d3 = {} 
        res = []
        for key,value in d1.items():
            if value not in d3:
                res.append(value)
                d3[value] = [key]
            else:d3[value].append(key) 
        res.sort()
        res.reverse()
        result = str()
        for i in range(len(res)):
            val = d3[res[i]]
            for i in range(len(val)):result+=d2[val[i]]
        return result