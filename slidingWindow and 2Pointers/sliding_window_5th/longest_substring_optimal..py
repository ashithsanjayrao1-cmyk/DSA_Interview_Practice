class Solution():
    def longestSubstring(self,s):

        n = len(s)


        hash_map = [-1] * 256

        max_len = 0

        l = 0

        r = 0


        while r < n:

            if hash_map[ord(s[r])] != -1:

                if hash_map[ord(s[r])] >= l:

                    l = hash_map[ord(s[r])] + 1

            length = (r-l+1)

            max_len = max(max_len,length)

            hash_map[ord(s[r])] = r


            r += 1

        return max_len

s1 = Solution()
print(s1.longestSubstring( "abcddabac"))