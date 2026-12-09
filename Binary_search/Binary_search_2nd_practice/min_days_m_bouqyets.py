class Solution():
    def possible(self,blooday,day,m,k):
        n = len(blooday)

        count = 0 
        bouquets = 0

        for i in range(n):
            if blooday[i] <= day:
                count +=1
            else:
                bouquets += (count//k)
                count = 0
        bouquets += (count//k)

        return bouquets >= m

    def linearSearch(self,n,arr,m,k):
        n = len(arr)
        low = min(arr)
        high = max(arr)


        for i in range(low,high+1):
            if self.possible(arr,i,m,k):
                return i


        return -1

s1 = Solution()
print(s1.linearSearch(n = 8, arr = [7, 7, 7, 7, 13, 11, 12, 7], m = 2, k = 3))
             