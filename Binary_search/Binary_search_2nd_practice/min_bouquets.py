class SOlution():
    def minimumDays(self,bloomday,day,k):

        n = len(bloomday)

        bouquets = 0

        curr_rose = 0

        for i in range(n):
            if bloomday[i] <= day:
                curr_rose += 1


                if curr_rose == k:

                    bouquets += 1

                    curr_rose = 0

            else:
                curr_rose = 0

        return bouquets

    def binarySearch(self,arr,m,k):

        n = len(arr)

        if n < m*k:
            return -1


        low = min(arr)
        high = max(arr)


        while low <= high:

            mid = (low+high)//2

            if self.minimumDays(arr,mid,k) < m:

                low = mid+1

            else:

                high = mid-1

        return low
s1= SOlution()
print(s1.binarySearch( [7, 7, 7, 7, 13, 11, 12, 7], m = 2, k = 3))

                

    




