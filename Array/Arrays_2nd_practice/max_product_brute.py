class Solution():
    def maxProduct(self,arr):
        n = len(arr)

        max_product = float('-inf')

        for i in range(n):
            current_product = 1
            for j in range(i,n):
                current_product = current_product * arr[j]
                max_product = max(current_product,max_product)

        return max_product

s1 = Solution()

print(s1.maxProduct([4,5,3,7,1,2]))