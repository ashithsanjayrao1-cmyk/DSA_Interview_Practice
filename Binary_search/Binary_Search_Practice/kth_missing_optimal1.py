class Solution():
    def kMissinng(self,arr,k):

        n = len(arr)

        low = 0


        high = n-1


        while low <= high:
            mid = (low+high)//2

            missing = arr[mid] - (mid+1)

            if missing < k:
                low = mid+1

            else:
                high = mid-1

        return k+low
    

s1 = Solution()
print(s1.kMissinng(arr = [1, 4, 6, 8, 9], k = 3))
    