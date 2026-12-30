class Solution():
    def max_product(self,arr):

        n = len(arr)

        maxii = float('-inf')

        preff = 1

        suff = 1


        for i in range(n):

            if preff == 0:
                preff = 1

            if suff == 0:
                suff =1



            preff *= arr[i]

            suff *= arr[n-i-1]

            maxii = max(maxii,preff,suff)

        return maxii

s1 = Solution()
print(s1.max_product([1, -2, 3, 4, -4, -3]))