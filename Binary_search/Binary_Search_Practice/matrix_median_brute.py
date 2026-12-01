class Solution():
    def matrixMedian(self,matrix):
        n = len(matrix)
        m = len(matrix[0])

        arr = []

        for i in range(n):
            for j in range(m):
                arr.append(matrix[i][j])

        arr.sort()

        mid_index = (n*m)//2

        return arr[mid_index]
s1 = Solution()
print(s1.matrixMedian([ [1, 4, 9], [2, 5, 6], [3, 7, 8] ]))