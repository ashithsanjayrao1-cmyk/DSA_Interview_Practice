import math
class Solution():
    def findBanana(self,piles,h):
        n = len(piles)

        total_hour = 0


        for i in range(n):

            total_hour += math.ceil(piles[i]/h)

        return total_hour


    def linearSearch(self,n,piles,h):
        low = 1

        high = max(piles)


        for i in range(low,high+1):

            req = self.findBanana(piles,i)

            if req <= h:
                return i
        return -1
s1 = Solution()
print(s1.linearSearch(n=2, piles=[10, 10], h=10))
