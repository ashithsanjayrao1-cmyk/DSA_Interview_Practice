class Solution():
    def rotateMatrix(self,matrix):
        n = len(matrix)
        m = len(matrix[0])

        for i in range(n-2):

            for j in range(i+1,n):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]

        for i in range(n):
            matrix[i].reverse()

        return matrix

s1 = Solution()
print(s1.rotateMatrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))