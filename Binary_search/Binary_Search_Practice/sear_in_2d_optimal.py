class Solution():
    def BinarySearch(self,matrix,target):
        n = len(matrix)
        m = len(matrix[0])

        low = 0

        high = (n*m)-1

        while low <= high:
            mid = (low+high)//2

            row = mid // m
            col = mid % m

            mid_val = matrix[row][col]

            if mid_val == target:
                return True

            elif mid_val > target:
                high = mid-1

            else:
                low = mid+1

        return False

s1 = Solution()

print(s1.BinarySearch([ [1, 2, 3, 4], [5, 6, 7, 1], [9, 10, 11, 12] ], target = 8))