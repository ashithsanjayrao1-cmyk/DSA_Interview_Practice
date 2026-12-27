class Solution():
    def kadanes_Algortihtm(self,arr):

        n = len(arr)

        max_sum = float('-inf')

        curr_sum = 0

        for i in range(n):

            curr_sum += arr[i]

            if curr_sum > max_sum:
                max_sum = curr_sum


            if curr_sum < 0:
                curr_sum = 0


        return max_sum
s1 = Solution()
print(s1.kadanes_Algortihtm([-2,-3,-7 ,-2,-10,-4]))
