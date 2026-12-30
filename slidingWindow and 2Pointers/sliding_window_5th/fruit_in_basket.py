class Solution():
    def fruit_in_basket(self,arr):

        n = len(arr)
        hash_map = {}

        max_len = 0


        l = 0
        r = 0

        while r < n:

            hash_map[arr[r]] = hash_map.get(arr[r],0)+1


            if len(hash_map) > 2:

                hash_map[arr[l]] -= 1

                if hash_map[arr[l]] == 0:

                    del hash_map[arr[l]]


                l += 1

            if len(hash_map) <= 2:

                max_len = max(max_len,(r-l+1))

            r+= 1
        return max_len

s1 = Solution()

print(s1.fruit_in_basket([1, 2, 3, 2, 2]))

            