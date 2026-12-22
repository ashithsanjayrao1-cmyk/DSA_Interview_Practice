class Solution():
    def printMatrixSpiralManner(self,matrix):
        n = len(matrix)
        m = len(matrix[0])

        top = 0
        left = 0

        bottom = n-1
        right = m-1

        ans = []

        while top <= bottom and left <= right:

            for i in range(left,right+1):

                ans.append(matrix[top][i])

            top += 1

            for i in range(top,bottom+1):

                ans.append(matrix[i][right])
            right -=1


            if top <= bottom:

                for i in range(right , left -1 ,-1):

                    ans.append(matrix[bottom][i])

                bottom -=1

            if left <= right:

                for i in range(bottom,top-1,-1):
                    ans.append(matrix[i][left])

                left += 1

        return ans

s1 = Solution()
print(s1.printMatrixSpiralManner([[1, 2], [3, 4], [5, 6], [7, 8]]))
