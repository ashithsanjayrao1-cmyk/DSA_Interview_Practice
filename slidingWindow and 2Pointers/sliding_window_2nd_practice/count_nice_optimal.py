class Solution():
    def niceSubarrays(self,arr,k):
        if k < 0:
            return 0
        
        n = len(arr)

        l = 0
        r = 0
        count = 0

        odd_count = 0

        while r < n:

            if arr[r] % 2 == 1:
                odd_count += 1

            while odd_count > k:

                if arr[l] % 2 == 1:

                    odd_count -=1
                l +=1

            count += (r-l+1)
            r += 1

        return count




    

    def nice(self,arr,k):

        return self.niceSubarrays(arr,k) - self.niceSubarrays(arr,k-1)

s1 = Solution()
print(s1.nice([1, 1, 2, 1, 1] , k = 3))
    

        