class Solution():
    def canWePlace(self,arr,dist,k):

        cow_placed = 1
        n = len(arr)


        last_placd = arr[0]


        for i in range(1,n):

            if arr[i] - last_placd >= dist:
                cow_placed += 1

                last_placd = arr[i]

            if cow_placed >= k:
                return True

        return False


    def binarySearch(self,arr,k):

        arr.sort()

        low = 1

        high = arr[-1] - arr[0]


        while low <= high:
            mid = (low+high)//2

            canwe = self.canWePlace(arr,mid,k) 

            if canwe == True:
                low = mid+1

            else:
                high = mid-1

        return high

s1 = Solution()
print(s1.binarySearch(k = 4, arr = [0, 3, 4, 7, 10, 9]))
        
