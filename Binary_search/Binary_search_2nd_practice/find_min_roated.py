class Solution():
    def minRoated(self,arr):

        n = len(arr)

        low = 0
        high = n-1

        mini = float('inf')

        while low <= high:

            mid = (low+high)//2

            if arr[low] <= arr[high]:

                mini = min(mini,arr[low])
                break


            if arr[low] <= arr[mid]:
                mini = min(mini,arr[low])
                low = mid+1

            else:

                mini = min(mini,arr[mid])
                
                high = mid-1

        return mini

s1 = Solution()
print(s1.minRoated([4, 5, 6, 7, 0, 1, 2, 3]))


                
