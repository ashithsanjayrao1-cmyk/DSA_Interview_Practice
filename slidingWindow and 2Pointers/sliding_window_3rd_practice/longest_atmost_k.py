class Solution():

    def longestSubstring(self,s,k):

        n = len(s)

        hash_map = {}

        l = 0

        max_len = 0
        r = 0

        while r < n:
            hash_map[s[r]] = hash_map.get(s[r],0) + 1

            while len(hash_map) > k:

                hash_map[s[l]] -= 1

                if hash_map[s[l]] == 0:
                    del hash_map[s[l]]

                l += 1

            if len(hash_map) <= k:

                length = (r-l+1)

                max_len = max(length,max_len)

            r +=1
        return max_len
s1 = Solution()
print(s1.longestSubstring("abcddefg" , k = 3))

            