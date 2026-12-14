class Solution():
    def subarrays(self,arr,k):

        if k < 0:
            return 0 

        
        n = len(arr)
        l = 0
        r = 0
        count = 0


        seen = {}

        while r < n:

            seen[arr[r]] = seen.get(arr[r],0) + 1


            while len(seen) > k:
                seen[arr[l]]-=1
                if seen[arr[l]] == 0:
                    del seen[arr[l]]
                l +=1

            

            count += (r-l+1)

            r +=1

        return count

    def sub(self,arr,k):
        return self.subarrays(arr,k) - self.subarrays(arr,k-1)


s1= Solution()
print(s1.sub([1, 2, 1, 2, 3], k = 2  

))


