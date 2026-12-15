class Solution():
    def maxPoints(self,arr,k):
        n = len(arr)

        left_sum = 0

        right_sum = 0


        for i in range(k):
            left_sum += arr[i]

        max_points = left_sum


        r = n-1


        for i in range(k-1,-1,-1):
            left_sum -= arr[i]

            right_sum += arr[r]

            r-=1

            max_points = max(max_points,left_sum + right_sum)


        return max_points

s1 = Solution()
print(s1.maxPoints([1, 2, 3, 4, 5, 6] , k = 3))
