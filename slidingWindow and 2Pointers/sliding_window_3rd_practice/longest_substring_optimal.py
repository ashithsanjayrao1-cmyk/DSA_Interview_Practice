class Solution():
    def longestSubstring(self,s,k):
        n = len(s)

        if k <= 0 or n == 0:
            return 0
        

        max_len = 0 

        hash_map = {}

        l = 0

        r = 0

        while r < n:

            hash_map[s[r]] = hash_map.get(s[r],0) + 1


            if len(hash_map) > k:

                hash_map[s[l]] -= 1

                if hash_map[s[l]] == 0:
                    del hash_map[s[l]]

                l +=1

            lenght = (r-l+1)

            if len(hash_map) <= k:

                max_len = max(max_len,lenght)

            r +=1

        return max_len

s1 = Solution()

print(s1.longestSubstring(s = "aababbcaacc" , k = 2))

            