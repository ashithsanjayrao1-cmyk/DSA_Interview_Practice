class Solution():
    def searchInsert(self,arr,target):
        n = len(arr)
        low = 0
        high = n-1

        while low<=high:
            mid = (low+high)//2


            if arr[mid] >= target:
                high = mid-1

            else:
                low = mid+1


        return low

s1= Solution()
print(s1.searchInsert([1, 3, 5, 6], target = 5))