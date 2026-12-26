class Solution:
    def toggleLightBulbs(self, bulbs):
        d1 = {}
        result = list()
        for i in range(len(bulbs)):
            if bulbs[i] not in d1:d1[bulbs[i]] = True 
            else:d1[bulbs[i]] = not d1[bulbs[i]] 
        for key,value in d1.items():
            if value==True:result.append(key)
        if len(result)!=0:return sorted(result)
        else:return []
        