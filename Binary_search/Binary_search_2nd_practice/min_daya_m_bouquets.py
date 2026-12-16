class Solution():
    def numberOfBouquets(self,bloomDay,day,k):

        n = len(bloomDay)

        curr_rose = 0
        bouqutes = 0



        for i in range(n):

            if bloomDay[i] <= day:
                curr_rose +=1

                if curr_rose == k:

                    bouqutes += 1

                    curr_rose = 0

            else:

                curr_rose = 0

        return bouqutes

    def binarySearch(self,arr,m,k):

        if m*k > len(arr):
            return -1

        

        low = min(arr)

        high = max(arr)

        while low <= high:
            mid = (low+high)//2

            countBouquets = self.numberOfBouquets(arr,mid,k)


            if countBouquets >= m:
                high = mid-1

            else:
                low = mid+1

        return low

s1 = Solution()
print(s1.binarySearch(arr = [7, 7, 7, 7, 13, 11, 12, 7], m = 2, k = 3))
    





                