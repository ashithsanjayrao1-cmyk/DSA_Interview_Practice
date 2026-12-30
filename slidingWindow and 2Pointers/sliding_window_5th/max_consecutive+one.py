class Solution():
    def max_consecutive_ones(self,arr,k):
        n = len(arr)


        l = 0
        r = 0
        max_len = 0

        zeroes = 0

        while r < n:

            if arr[r] == 0:
                zeroes += 1


            if zeroes > k:

                if arr[l] == 0:

                    zeroes -=1

                l +=1 


            if zeroes <= k:

                max_len = max(max_len,(r-l+1))


            r += 1

        return max_len

s1 = Solution()

print(s1.max_consecutive_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0] , k = 3

))

                

