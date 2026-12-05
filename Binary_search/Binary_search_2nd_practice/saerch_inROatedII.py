class Solution():
    def searchRoated(self,arr,k):
        n = len(arr)
        low = 0
        high = n-1

        while low <= high:
            mid = (low+high)//2

            if arr[mid] == k:
                return True


            if arr[low] == arr[mid] == arr[high]:
                low += 1
                high -= 1

                continue

            if arr[low] <= arr[mid]:
                if k <= arr[low] or k > arr[mid]:
                    low = mid+1

                else:
                    high = mid-1

            elif arr[mid] <= arr[high]:
                if k < arr[mid] or k > arr[high]:
                    high = mid-1

                else:
                    low = mid+1

        return False

s1 = Solution()
print(s1.searchRoated( [0,0,0,0,0,0,0,0], k = 0))