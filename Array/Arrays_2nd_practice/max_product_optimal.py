class Solution():
    def maxProduct(self,arr):

        n = len(arr)

        prefix = 1
        sufix =1
        max_prod = float('-inf')

        for i in range(n):
            if prefix == 0:
                prefix = 1
            if sufix == 0:
                sufix = 1

            prefix = prefix * arr[i]

            sufix = sufix * arr[n-i-1]

            max_prod = max(max_prod,prefix,sufix)

        return max_prod

s1 = Solution()

print(s1.maxProduct([1,-2,3,4,-4,-3]))
