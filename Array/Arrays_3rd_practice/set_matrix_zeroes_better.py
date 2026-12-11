class Solution():
    def setMatrixZeroes(self,matrix):
        n = len(matrix)
        m = len(matrix[0])

        row_mark = [1] * n
        col_mark = [1] * m

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    row_mark[i] = 0
                    col_mark[j] = 0


        for i in range(n):
            for j in range(m):
                if row_mark[i] == 0 or col_mark[j] == 0:
                    matrix[i][j] = 0


        return matrix

s1 = Solution()
print(s1.setMatrixZeroes([[1,1,1],[1,0,1],[1,1,1]]))


