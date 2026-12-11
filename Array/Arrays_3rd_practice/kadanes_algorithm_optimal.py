class Solution():
    def kadanes_algorithm(self,arr):
        n = len(arr)

        max_sum = float('-inf')

        sum = 0

        for i in range(n):
            

            sum += arr[i]

            max_sum = max(sum,max_sum)

            if sum < 0:
                sum = 0

        return max_sum
s1 = Solution()
print(s1.kadanes_algorithm([2, 3, 5, -2, 7, -4]))