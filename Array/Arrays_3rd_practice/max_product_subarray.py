class Solution():
    def maxProduct(self,arr):
        n = len(arr)

        max_product = float('-inf')

        for i in range(n):
            curr = 1
            for j in range(i,n):
                curr *= arr[j]

                max_product = max(max_product,curr)

        return max_product

s1 = Solution()
print(s1.maxProduct([-5, 0, -2]))
