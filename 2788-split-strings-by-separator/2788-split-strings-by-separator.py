class Solution:
    def splitWordsBySeparator(self, words, separator):
        result = list()
        for i in range(len(words)):
            temp = list(words[i].split(separator))
            result.extend(temp)
        res = list()
        for i in range(len(result)):
            if len(result[i])>0:res.append(result[i])
        return res