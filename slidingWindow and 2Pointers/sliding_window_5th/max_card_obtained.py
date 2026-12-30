class Solution():
    def maxCard(self,arr,k):
        n = len(arr)

        lsum = 0
        rsum = 0

        max_sum = 0

        for i in range(k):
            lsum += arr[i]
            max_sum = lsum


        rsum_index = n-1

        for i in range(k-1,-1,-1):

            lsum = lsum - arr[i]

            rsum += arr[rsum_index]

            rsum_index -= 1

            max_sum = max(max_sum,lsum+rsum)

        return max_sum

s1 = Solution()
print(s1.maxCard([1, 2, 3, 4, 5, 6] , k = 3))


