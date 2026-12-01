class Solution():
    def niceProblem(self,arr,k):
        def atmost(k):
            n = len(arr)
            l = 0 
            r = 0

            odd_count = 0
            count = 0
            

            while r < n:
                if arr[r] % 2 == 1:
                    odd_count +=1

                if odd_count > k:
                    if arr[l] % 2 == 1:
                        odd_count -=1
                    l+=1
                count += (r-l+1)
                r+=1
            return count
        return atmost(k) - atmost(k-1)


s1 =Solution()
print(s1.niceProblem([1, 1, 2, 1, 1] , k = 3))

