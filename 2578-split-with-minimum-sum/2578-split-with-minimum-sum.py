class Solution:
    def splitNum(self, num):
        l1 = [] 
        while num>0:
            l1.append(num%10) 
            num = num // 10 
        l1.sort()
        first_num = str(l1[0])
        seacond_num = str(l1[1]) 
        for i in range(2,len(l1)):
            if i%2==0:first_num+=str(l1[i])
            else:seacond_num+=str(l1[i]) 
        return int(first_num)+int(seacond_num)