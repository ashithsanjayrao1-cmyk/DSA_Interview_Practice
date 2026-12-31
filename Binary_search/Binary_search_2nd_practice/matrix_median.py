class Solution():

    def upperbound(self,arr,x):

        n = len(arr)
        low = 0 

        high = n - 1

        ans = n 


        while low <= high:

            mid = (low+high)//2

            if arr[mid] > x:

                ans = mid

                high = mid-1
            else:

                low = mid+1

        return ans

    def blackBox(self,matrix,x):
        n = len(matrix)

        count = 0

        for i in range(n):

            count += self.upperbound(matrix[i],x)
        return count

    
    def matrixMedian(self,matrix):

        n = len(matrix)
        m = len(matrix[0])


        low = min(matrix[i][0] for i in range(n))

        high = max(matrix[i][m-1] for i in range(m))


        req = (n*m) // 2


        while low <= high:

            mid = (low+high)//2

            smaller_equals = self.blackBox(matrix,mid)

            if smaller_equals <= req:
                low = mid+1
            else:

                high = mid-1


        return low
s1 = Solution()
print(s1.matrixMedian([ [1, 4, 9], [2, 5, 6], [3, 7, 8] ]))