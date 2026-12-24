class Solution():
    def rotateMatrix(self,matrix):

        n = len(matrix)
        m = len(matrix[0])

        #here we should arrange first row to last column , 2nd row to 2nd last col,3rdrow to 1st column
        #(0,0) -> (0,2)
        #(0,1) -> (1,2)
        #(0,2) -> (2,2)

        #(i,j) = (j,(n-0))

        #initially n-0 then n-1 then n-2

        ans = [[0] * n for _ in range(m)]


        for i in range(n):
            for j in range(m):

               ans[j] [n-1-i] = matrix[i][j]

        return ans
s1 = Solution()
print(s1.rotateMatrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))

    


