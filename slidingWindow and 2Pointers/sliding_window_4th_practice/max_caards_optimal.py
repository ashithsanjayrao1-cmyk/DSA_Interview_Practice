class Solution():
    def max_cards(self,arr,k):
        n = len(arr)
        lsum = 0
        rsum = 0

        max_sum = 0

        for i in range(k):
            lsum = lsum + arr[i]

            max_sum = lsum

        right_index = n-1


        for i in range(k-1,-1,-1):

            lsum = lsum - arr[i]
            rsum = rsum + arr[right_index]
            right_index -= 1

            max_sum = max(lsum + rsum,max_sum)

        return max_sum

s1 = Solution()
print(s1.max_cards( [1, 2, 3, 4, 5, 6] , k = 3))