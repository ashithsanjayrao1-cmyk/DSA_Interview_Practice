class Solution():
    def searchIn2D(self,matrix,target):
        n = len(matrix)
        m = len(matrix[0])

        if not matrix or not matrix[0]:
            return False


        low = 0

        high = (n*m)-1


        while low <= high:
            mid = (low+high)//2

            row = mid // m

            col = mid % m


            mid_valut = matrix[row][col]
            if mid_valut == target:
                return True

            elif mid_valut < target:

                low = mid+1
            else:

                high = mid-1

        return False
s1 = Solution()
print(s1.searchIn2D([ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12] ], target = 8))

    
