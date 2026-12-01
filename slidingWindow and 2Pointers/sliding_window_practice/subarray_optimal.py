class Solution():
    def subarray(self,arr,k):

        def atmost(k):

            n = len(arr)

            l = 0
            r = 0
            hash_map = {}

            count = 0

            while r < n:

                hash_map[arr[r]] = hash_map.get(arr[r],0)+1

                while len(hash_map) > k:

                    hash_map[arr[l]] -= 1

                    if hash_map[arr[l]] == 0:
                        del hash_map[arr[l]]




                    l += 1

                count = count + (r-l+1)
                r +=1

            return count
        return atmost(k) - atmost(k-1)

s1 = Solution()
print(s1.subarray([1,2,1,2,3], k = 2  ))