class Solution():
    def subarrays(self,arr,k):
        n = len(arr)

        count = 0
        

        for i in range(n):
            hash_map = {}

            for j in range(i,n):

                hash_map[arr[j]] = hash_map.get(arr[j],0) + 1

                if len(hash_map) == k:

                    count += 1

                elif len(hash_map) > k:
                    break

        return count

s1 = Solution()
print(s1.subarrays([1, 2, 1, 2, 3], k=2))

                
