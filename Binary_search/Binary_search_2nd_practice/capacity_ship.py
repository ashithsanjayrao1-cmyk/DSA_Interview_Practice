class SOlution():

    def findDays(self,weights,capacity):


        #first we should find days that can ship with i days
        #We will check if we hold this weight can we ship that in d days 
        #Then we will do binary search on weighths from max(arr) to sum(arr)
        #if the days > reqdays we will move low by mid+1 else we will dec high to mid-1


        curr_day = 1

        curr_weight = 0

        n = len(weights)

        for i in range(n):

            if weights[i] + curr_weight > capacity:

                curr_day += 1

                curr_weight = weights[i]

            else:
                curr_weight += weights[i]

        return curr_day


    def binarySearch(self,arr,days):
        low = max(arr)
        high = sum(arr)

        while low <= high:
            mid = (low+high)//2

            find_days = self.findDays(arr,mid)

            if find_days > days:
                low = mid + 1
            else:
                high = mid-1

        return low

s1 = SOlution()
print(s1.binarySearch( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5))
