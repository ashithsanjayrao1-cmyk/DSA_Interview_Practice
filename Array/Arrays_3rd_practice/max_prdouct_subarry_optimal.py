class Solution():
    def maxProduct(self,arr):
        n = len(arr)

        prefix= 1
        sufix = 1

        max_product = float('-inf')

        for i in range(n):
            if prefix == 0:
                prefix = 1
            if sufix == 0:
                sufix = 1

            prefix *= arr[i]
            sufix *= arr[n-i-1]
            max_product = max(max_product,prefix,sufix)
           
        return max_product


s1 = Solution()
print(s1.maxProduct([1,-2,3,4,-4,-3]))
