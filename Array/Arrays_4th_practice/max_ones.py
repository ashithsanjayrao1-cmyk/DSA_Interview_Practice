class Solution():
    def maxConsecutiveOnes(self,arr):
        n = len(arr)

        max_ones = 0

        count = 0


        for i in range(n):
            if arr[i] == 1:
                count += 1

                max_ones = max(max_ones,count)

            if arr[i] == 0:
                count = 0

        return max_ones

s1 = Solution()
print(s1.maxConsecutiveOnes([1, 1, 0, 0, 1, 1, 1, 0]))

