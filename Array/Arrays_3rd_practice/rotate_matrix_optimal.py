class Solution():
    def rotate(self,matrix):
        n = len(matrix)

        for i in range(n-1):
            for j in range(i+1,n):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]


        for i in range(n):

            matrix[i].reverse()
s1 = Solution()
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
s1.rotate(mat)
print(mat)
