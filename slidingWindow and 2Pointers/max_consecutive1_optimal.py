class Solution():
    def max_ones(self,arr,k):
        n = len(arr)
        max_ones = 0

        l = 0
        r = 0

        zeroes = 0


        while r < n:
            if arr[r] == 0:
                zeroes +=1

            while zeroes > k:
                if arr[l] == 0:
                    zeroes -=1
                l +=1

            if zeroes <= k:
                max_ones = max(max_ones,(r-l+1))

            r+=1
        return max_ones

s1= Solution()
print(s1.max_ones( [1, 1, 0, 0, 1] , k = 3))
