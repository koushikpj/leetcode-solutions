class Solution:
    def getTranspose(self,matrix,n):
        kpj=0
        res = list()
        while kpj<n:
            temp = list()
            for i in range(len(matrix)):
                temp.append(matrix[i][kpj])
            kpj+=1 
            res.append(temp)
        return res
    def oddCells(self, m, n, indices):
        matrix = [[0]*n]*m 
        rows = list()
        cols = list()
        for i in range(len(indices)):
            rows.append(indices[i][0])
            cols.append(indices[i][-1]) 
        for i in range(len(rows)):
            matrix[rows[i]] = [x+1 for x in matrix[rows[i]]] 
        matrix = self.getTranspose(matrix,n) 
        
        for i in range(len(cols)):
            matrix[cols[i]] = [x+1 for x in matrix[cols[i]]] 
        result = list()
        for i in range(len(matrix)):result+=matrix[i]
        val = 0 
        for i in range(len(result)):
            if result[i]%2!=0:val+=1 
        return val