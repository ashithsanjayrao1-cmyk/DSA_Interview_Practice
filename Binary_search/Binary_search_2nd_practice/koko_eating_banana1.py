import math
class Solution():
    def kokoEatingBanana(self,piles,h):
        n = len(piles)

        total_hours = 0



        for i in range(n):

            total_hours += math.ceil(piles[i]/h)

        return total_hours



    def binarySearch(self,arr,h):
        low = 1
        high = max(arr)

        while low <= high:
            mid = (low+high)//2

            total_hours = self.kokoEatingBanana(arr,mid)

            if total_hours > h:

                low = mid+1

            else:

                high = mid-1

        return low

s1 =Solution()
print(s1.binarySearch(arr = [7,15,6,3],h = 8))


        
                