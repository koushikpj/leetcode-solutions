class SnapshotArray:
    def __init__(self, length):
        self.d1 = {}
        self.snapp_id = 0
    def set(self, index, val):
        if index not in self.d1:
            self.d1[index] = {} 
        self.d1[index][self.snapp_id] = val
    def snap(self):
        self.snapp_id+=1 
        return self.snapp_id-1
    def get(self, index, snap_id):
        if index not in self.d1:return 0
        while snap_id>=0:
            if snap_id in self.d1[index]:return self.d1[index][snap_id]
            else:snap_id-=1 
        return 0
        
        


