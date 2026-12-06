class Solution():

    def binarySearch(self,arr,target):


        n = len(arr)
        low = 0 
        high = n-1

        while low <= high:
            mid = (low+high)//2

            if arr[mid] == target:
                return True
            elif arr[mid] < target:
                low = mid+1

            else:
                high = mid-1

        return False

    def searchIn2D(self,matrix,target):

        n = len(matrix)
        m = len(matrix[0])


        for i in range(n):

            if matrix[i][0] <= target and target <= matrix[i][m-1]:

                return self.binarySearch(matrix[i],target)

        return False


s1 = Solution()

print(s1.searchIn2D([ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12] ], target = 8))