class Solution():

    def searchX(self,arr,target):
        n = len(arr)

        low = 0
        high = n-1


        while low <=high:
            mid = (low+high)//2

            if arr[mid] == target:
                return mid

            elif arr[mid] < target:
                low = mid+1

            else:
                high = mid-1

        return -1
s1 = Solution()
print(s1.searchX([-1,0,3,5,9,12], target = 9))