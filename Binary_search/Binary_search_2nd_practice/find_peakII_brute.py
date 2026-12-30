class Solution():
    def findPeakElement(self,matrix):
        n = len(matrix)
        m = len(matrix[0])



        max_val = -1

        max_coordinate = -1


        for i in range(n):
            for j in range(m):

                if matrix[i][j] > max_val:
                    max_val = matrix[i][j]

                    max_coordinate = [i,j]

        return max_coordinate
s1 = Solution()
print(s1.findPeakElement([[10, 20, 15], [21, 30, 14], [7, 16, 32]]))