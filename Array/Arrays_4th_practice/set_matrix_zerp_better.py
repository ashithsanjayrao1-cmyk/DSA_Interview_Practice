class Solution():
    def set_matrix_zero(self,matrix):
        n = len(matrix)
        m = len(matrix[0])

        row_mark = [-1] * n

        col_mark = [-1] * m


        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:

                    row_mark[i] = 0
                    col_mark[j] = 0


        for i in range(n):
            for j in range(m):
                if col_mark[j] == 0 or row_mark[i] == 0:
                    matrix[i][j] = 0 


        return matrix

s1 = Solution()
print(s1.set_matrix_zero( [[1,1,1],[1,0,1],[1,1,1]]))
