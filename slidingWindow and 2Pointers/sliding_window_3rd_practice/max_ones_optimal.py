class Solution():
    def maxOnes(self,arr,k):
        n = len(arr)

        l = 0
        r = 0

        max_ones = 0
        zeroes = 0


        while r < n:
            if arr[r] == 0:
                zeroes += 1


            if zeroes > k:
                if arr[l] == 0:
                    zeroes -=1

                l += 1

            if zeroes <= k:
               
                length = (r-l+1)

                max_ones = max(max_ones,length)

            r +=1

        return max_ones
s1 = Solution()
print(s1.maxOnes( [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0] , k = 3))

