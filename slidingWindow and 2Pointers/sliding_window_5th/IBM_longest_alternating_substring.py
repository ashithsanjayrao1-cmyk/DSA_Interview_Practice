class Solution():
    def longest_alternating_substring(self,s):

        n = len(s)
        max_len = 0

        l = 0
        r = 0


        while r < n:

            if r > 0 and s[r] == s[r-1]:
                l = r

            elif r-l >= 2 and s[r] != s[r-2]:

                l = r-1

            max_len = max(max_len,(r-l+1))
            r += 1

        return max_len

s1 = Solution()
print(s1.longest_alternating_substring('abcbabab'))