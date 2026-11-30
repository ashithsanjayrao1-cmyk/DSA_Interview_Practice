class Solution():
    def maxOnes(self,matrix):
        n = len(matrix)
        m = len(matrix[0])

        max_count = -1

        index = -1

        for i in range(n):
            row_count = 0
            for j in range(m):

                row_count += matrix[i][j]

            if row_count > max_count:
                max_count = row_count
                index = i
        return index

s1 = Solution()
print(s1.maxOnes([[1, 1, 1], [0, 0, 1], [0, 0, 0]]))

                