class Solution():
    def subarrays(self,arr,k):

        if k <= 0:
            return 0
        
        n = len(arr)


        l = 0
        r = 0

        hash_map = {}

        count = 0

        while r < n:

            hash_map[arr[r]] = hash_map.get(arr[r],0) + 1


            while len(hash_map) > k:

                hash_map[arr[l]] -= 1

                if hash_map[arr[l]] == 0:
                    del hash_map[arr[l]]

                l += 1

            count += (r-l+1)
            r += 1

        return count

    def subarrays1(self,arr,k):

       
        return self.subarrays(arr,k) - self.subarrays(arr,k-1)

s1 = Solution()
print(s1.subarrays1([1, 2, 1, 2, 3], k=2))
