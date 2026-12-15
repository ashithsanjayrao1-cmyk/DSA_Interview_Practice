import math
class Solution():
    def calculation(self,piles,h):
        total_hours = 0
        n = len(piles)


        for i in range(n):

            total_hours += math.ceil(piles[i]/h)

        return total_hours


    def binarySearch(self,n,piles,h):
        low = 1
        high = max(piles)

        while low <= high:
            mid = (low+high)//2

            total_hours = self.calculation(piles,mid)

            if total_hours <= h:
                high =mid-1

            else:
                low = mid+1

        return low
s1 = Solution()
print(s1.binarySearch(n=2, piles=[10, 10], h=10))