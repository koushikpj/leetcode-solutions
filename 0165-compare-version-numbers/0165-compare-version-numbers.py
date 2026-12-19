class Solution:
    def compareVersion(self, version1, version2):
        num1 = list(map(int,version1.split('.')))
        num2 = list(map(int,version2.split('.'))) 
        if len(num1)<len(num2):num1.extend([0]*(len(num2)-len(num1))) 
        if len(num2)<len(num1):num2.extend([0]*(len(num1)-len(num2)))
        for i in range(len(num1)):
            if num1[i]==num2[i]:continue 
            if num1[i]<num2[i]:return -1 
            if num1[i]>num2[i]:return 1 
        return 0
       