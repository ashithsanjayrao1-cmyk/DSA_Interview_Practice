class Solution():
    def search_2D_matrix(self,matrix,target):
        n = len(matrix)
        m = len(matrix[0])

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == target:
                    return True

        return False

s1 = Solution()
print(s1.search_2D_matrix([ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12] ], target = 8))