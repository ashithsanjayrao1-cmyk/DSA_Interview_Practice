class Solution():
    def longestSubstring(self,s):
        n = len(s)

        max_len = 0

        for i in range(n):
            hash_map = {}

            for j in range(i,n):

                if s[j] not in hash_map:
                    hash_map[s[j]] = hash_map.get(s[j],0) + 1

                    max_len = max(max_len,(j-i+1))

                else:

                    break

        return max_len

s1 = Solution()
print(s1.longestSubstring( "aaaa"))