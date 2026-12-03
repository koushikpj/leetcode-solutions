class Solution:
    def nearestDrone(self, drones, target):
        d1 = {}
        for i in range(len(drones)):
            val = drones[i] 
            Manhattan_distance = abs(val[0]-target[0])+abs(val[1]-target[1]) 
            if Manhattan_distance <= val[2]:
                if Manhattan_distance not in d1:d1[Manhattan_distance] = [i] 
                else:d1[Manhattan_distance].append(i) 
        if len(d1)==0:return -1
        else:return min(d1[min(d1)])
        