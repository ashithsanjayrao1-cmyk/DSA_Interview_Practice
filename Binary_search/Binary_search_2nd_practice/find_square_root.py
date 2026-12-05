class Solution():
    def squareRoot(self,num):

        low = 0
        high = num

        while low <= high:

            mid = (low+high)//2

            if num[mid]*num[mid] > num:
                high = mid-1

            else:
                low = mid+1

        return high

s1 = Solution()
print(s1.squareRoot(0))