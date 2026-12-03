class Solution():
    def upperBound(self,n,arr,x):

        low = 0
        high = n-1

        while low <-high:
            mid = (low+high)//2


            if arr[mid] > x:
                high = mid-1
            else:
                low = mid+1


        return high

s1 = Solution()
print(s1.upperBound(4,[1,2,2,3], x = 2))