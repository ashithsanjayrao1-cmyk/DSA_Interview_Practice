class Solution():

    def niceSubarrays(self,arr,k):

        n = len(arr)

        
        count = 0

        for i in range(n):
            odd_count = 0
            for j in range(i,n):

                if arr[j] % 2 == 1:
                    odd_count += 1

                j += 1

                if odd_count == k:

                    count += 1
                elif odd_count > k:
                    i += 1
                    break
                
                 
        return count
s1 = Solution()
print(s1.niceSubarrays([1, 1, 2, 1, 1] , k = 3))
            
