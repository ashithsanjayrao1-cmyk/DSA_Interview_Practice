class Solution():
    def search2D(self,matrix,target):
        n = len(matrix)
        m = len(matrix[0])

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == target:
                    return True
        return False

s1 = Solution()
print(s1.search2D([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], target = 8))