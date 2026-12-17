class Solution():
    def findPeak(self,arr):
        n = len(arr)

        if n == 0:
            return -1

        if n==1:
            return 0
        

        if arr[0] > arr[1]:
            return 0

        if arr[n-1] > arr[n-2]:
            return n-1


        for i in range(1,n-1):

            if arr[i] > arr[i+1] and arr[i] > arr[i-1]:

                return i

        return -1


s1 = Solution()
print(s1.findPeak( [1, 2, 3, 4, 5, 6, 7, 8, 5, 1]))

        