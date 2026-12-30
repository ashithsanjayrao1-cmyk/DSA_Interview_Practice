class Solution():
    def max_product_subarray(self,arr):
        n = len(arr)

        maxiii = 0

        for i in range(n):

            current_product = 1

            for j in range(i,n):

                current_product *= arr[j]

                if current_product > maxiii:

                    maxiii = current_product

        return maxiii

s1 = Solution()
print(s1.max_product_subarray([1, -2, 3, 4, -4, -3]))