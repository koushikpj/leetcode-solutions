class Solution:
    def isPrefixString(self, s, words):
        temp = ""
        for i in range(len(words)):
            temp+=words[i]
            if s.find(temp)!=-1:
                if temp==s:return True 
            else:return False 
        return False
        
        