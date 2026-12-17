class Solution():
    def findDayse(self,weight,capcity):

        n = len(weight)

        curr_day = 1

        curr_weight = 0

        for i in range(n):


            if weight[i] + curr_weight > capcity:

                curr_day += 1
                curr_weight = weight[i]

            else:

                curr_weight += weight[i]

        return curr_day


    def binarySearch(self,arr,days):
        n = len(arr)

        low = max(arr)

        high = sum(arr)

        while low <= high:
            mid = (low+high)//2

            n_of_days = self.findDayse(arr,mid)

            if n_of_days <= days:

                high = mid-1

            else:

                low = mid+1
        return low 
s1 = Solution()
print(s1.binarySearch([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5))



