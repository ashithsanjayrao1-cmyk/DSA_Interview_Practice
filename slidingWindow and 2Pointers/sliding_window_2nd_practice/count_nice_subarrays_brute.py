class Solution():
    def niceSubarrays(self,arr,k):
        n = len(arr)

        count = 0

        for i in range(n):
            odd_count = 0

            for j in range(i,n):

                if arr[j] % 2 == 1:
                    odd_count +=1


                if odd_count == k:
                    count +=1

                elif odd_count > k:
                    break

        return count
s1 = Solution()
print(s1.niceSubarrays([41, 3, 5] , k = 2))