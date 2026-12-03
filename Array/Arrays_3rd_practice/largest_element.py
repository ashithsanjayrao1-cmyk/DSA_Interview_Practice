class Solution():
    def largestElement(self,arr):
        n = len(arr)

        largest = arr[0]

        for i in range(n):

            if arr[i] > largest:
                largest = arr[i]

        return largest

s1 = Solution()
print(s1.largestElement([3, 3, 0, 99, -40]))




