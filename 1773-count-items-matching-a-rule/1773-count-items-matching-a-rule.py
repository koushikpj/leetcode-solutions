class Solution:
    def countMatches(self, items, ruleKey, ruleValue):
        result = 0 
        if ruleKey=='type':val=0 
        if ruleKey=='color':val=1 
        if ruleKey=='name':val=2
        for i in range(len(items)):
            temp = items[i] 
            if temp[val]==ruleValue:result+=1 
        return result
        