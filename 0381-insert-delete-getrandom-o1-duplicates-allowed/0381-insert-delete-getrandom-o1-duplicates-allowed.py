import random 
from collections import defaultdict
class RandomizedCollection:
    def __init__(self): 
        self.nums = [] 
        self.pos = defaultdict(set)
    def insert(self, val):
        con = val in self.pos and len(self.pos[val])>0 
        self.nums.append(val)
        self.pos[val].add(len(self.nums)-1)
        return not con
    def remove(self,val):
        if not self.pos or val not in self.pos or len(self.pos[val])<=0:return False 
        remove_idx = self.pos[val].pop() 
        last_idx = len(self.nums)-1 
        last_element = self.nums[-1] 
        if remove_idx!=last_idx:
            self.nums[remove_idx] = last_element 
            self.pos[last_element].remove(last_idx)
            self.pos[last_element].add(remove_idx)
        self.nums.pop()
        return True
    def getRandom(self):
        return random.choice(self.nums)


