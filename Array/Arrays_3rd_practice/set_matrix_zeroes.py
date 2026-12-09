class Solution():

    def markRow(self,matrix,m,i):
        for j in range(m):
            if matrix[i][j]!=0:
            
                matrix[i][j] = -1

    def markCol(self,matrix,n,j):

        for i in range(n):

            if matrix[i][j]!=0:
                matrix[i][j] = -1


        
    def setMatrixZeroes(self,matrix):
        n = len(matrix)
        m = len(matrix[0])


        for i in range(n):
            for j in range(m):

                if matrix[i][j] == 0:
                    self.markRow(matrix,m,i)
                    self.markCol(matrix,n,j)



        for i in range(n):
            for j in range(m):
                if matrix[i][j] == -1:
                    matrix[i][j] = 0

        return matrix

s1 = Solution()
print(s1.setMatrixZeroes([[1,1,1],[1,0,1],[1,1,1]]))