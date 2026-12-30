class Solution():
    def countBouqutes(self,bloomday,day,k):

        curr_bouquets = 0

        curr_rose = 0


        for i in range(len(bloomday)):

            if bloomday[i] <= day:


                curr_rose += 1

                if curr_rose == k:

                    curr_bouquets += 1

                    curr_rose = 0
            else:
                curr_rose = 0

        return curr_bouquets

            

    def binarySearch(self,arr,k,m):

        n = len(arr)

        if m * k > n:
            return -1

        

        low = min(arr)

        high = max(arr)

        while low <= high:

            mid = (low+high)//2


            days = self.countBouqutes(arr,mid,k)


            if days >= m:

                high =  mid-1

            else:
                low = mid+1

        return low
s1 = Solution()

print(s1.binarySearch([7, 7, 7, 7, 13, 11, 12, 7], k=3, m=2))  # Output: 12
print(s1.binarySearch([1, 10, 3, 10, 2], k=2, m=3))




