class Solution():
    def function(self,bloomday,day,m,k):
        count = 0
        bouquets = 0

        for i in range(len(bloomday)):
            if bloomday[i] <= day:
                count +=1
            else:

                bouquets += (count//k)
                count = 0
        bouquets += (count//k)
        return bouquets >= m
    
    def minimumDays(self,n,arr,m,k):

        if m*k > n:
            return -1
        

        low = min(arr)
        high = max(arr)

        while low <= high:
            mid = (low+high)//2

            if self.function(arr,mid,m,k):

               high = mid-1

            else:

                low = mid+1
        return low
s1 = Solution()
print(s1.minimumDays(n = 8, arr = [7, 7, 7, 7, 13, 11, 12, 7], m = 2, k = 3))

            