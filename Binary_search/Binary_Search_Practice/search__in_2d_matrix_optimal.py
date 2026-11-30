class Solution():
    def searchIn2D(self,matirx,target):
        n = len(matirx)
        m = len(matirx[0])

        row = 0
        col = m-1


        while row < n and col >= 0:
            if matirx[row][col] == target:
                return True
            elif matirx[row][col] > target:
                col-=1
            else:
                row+=1

        return False
s1 = Solution()
print(s1.searchIn2D( [ [1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30] ], target = 5))