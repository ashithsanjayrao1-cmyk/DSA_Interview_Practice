class Solution():
    def longestSubstring(self,arr,k):
        n = len(arr)

        max_len = 0


        


        for i in range(n):
            hash_map = {}
            for j in range(i,n):

                hash_map[arr[j]] = hash_map.get(arr[j],0) + 1

                if len(hash_map) <= k:

                    length = (j-i+1)

                    max_len = max(max_len,length)



                else:

                    break
        return max_len

s1 = Solution()
print(s1.longestSubstring("aababbcaacc" , k = 2))


