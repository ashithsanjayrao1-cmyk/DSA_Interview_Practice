class Solution():
    def medianTwo(self,matrix):

        n = len(matrix)
        m = len(matrix[0])


        ls = []

        for i in range(n):

            for j in range(m):


                ls.append(matrix[i][j])

        ls.sort()

        return ls[(n*m)//2]
s1 = Solution()

print(s1.medianTwo([ [1, 4, 9], [2, 5, 6], [3, 7, 8] ] ))