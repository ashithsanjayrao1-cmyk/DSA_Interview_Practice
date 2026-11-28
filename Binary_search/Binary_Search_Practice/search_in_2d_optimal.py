class Solution():
    def search_In_2D(self,matrix,target):
        n = len(matrix)
        m = len(matrix[0])

        low = 0

        high = n*m-1

        while low<=high:

            mid = (low+high)//2

            row = mid//m

            col = mid%m


            mid_val = matrix[row][col]

            if mid_val == target:
                return True

            elif mid_val < target:
                low = mid+1

            else:
                high = mid-1


        return False
s1 = Solution()
print(s1.search_In_2D( [ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12] ], target = 8

))



