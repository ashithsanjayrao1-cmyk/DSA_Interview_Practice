class Solution():
    def max_adjacent_elemnt(self,s):

        n = len(s)

        l = 0
        r = 0

        max_len = 0

        while r < n:


            if r > 0 and s[r] ==  s[r-1]:
                l = r

            elif r-1 >= 2 and s[r] != s[r-2]:

                l = r-1

            max_len = max(max_len,(r-l+1))

            r += 1
        return max_len
s1 = Solution()
print(s1.max_adjacent_elemnt('baaba'))




