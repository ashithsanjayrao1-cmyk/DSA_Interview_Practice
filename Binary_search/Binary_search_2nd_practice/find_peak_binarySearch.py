class Solution():
    def findPeak(self,arr):
        n = len(arr)

        low = 1
        high = n-2
        


        if arr[0] > arr[1]:
            return 0

        if arr[n-1] > arr[n-2]:
            return n-1


        if n == 0:
            return -1

        if n == 1:
            return 0


        while low <= high:
            mid = (low+high)//2

            if arr[mid] > arr[mid-1] and arr[mid] > arr[mid+1]:
                return mid


            if arr[mid] > arr[mid-1]:
                low = mid+1

            elif arr[mid] > arr[mid+1]:
                high = mid-1

            else:
                low = mid+1


        return low

s1 = Solution()
print(s1.findPeak([1, 2, 3, 4, 5, 6, 7, 8, 5, 1]


))