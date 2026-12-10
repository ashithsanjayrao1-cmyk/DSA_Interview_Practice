class Solution():
    def func(self,weights,capacity):

        n = len(weights)

        days = 1
        load = 0

        for i in range(n):
            if weights[i] + load > capacity:
                days +=1

                load = weights[i]

            else:

                load += weights[i]

        return days

    def binarySearch(self,weight,days):
        low = max(weight)
        high = sum(weight)


        while low <= high:
            mid = (low+high)//2
            n0_of_days = self.func(weight,mid)

            if n0_of_days <= days:
                high = mid-1

            else:
                low = mid+1

        return low
s1 = Solution()

print(s1.binarySearch( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5))