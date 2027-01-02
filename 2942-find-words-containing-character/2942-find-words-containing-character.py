class Solution:
    def findWordsContaining(self, words, x):
        result = list()
        for i in range(len(words)):
            if words[i].rfind(x)!=-1:result.append(i)
        return result
        