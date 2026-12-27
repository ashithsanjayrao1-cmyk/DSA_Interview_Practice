class Solution():
    def minimumWindow(self,s,t):
        n = len(s)


        l = 0
        r = 0

        m = len(t)

        hash_map = [0] * 256

        start_index = -1

        min_len = float('inf')


        count = 0

        for i in range(m):

            hash_map[ord(t[i])] += 1


        while r < n:

            if hash_map[ord(s[r])] > 0:

                count += 1


            hash_map[ord(s[r])] -= 1


            while count == m:
                if (r-l+1) < min_len:

                    min_len = (r-l+1)
                    start_index = l

                hash_map[ord(s[l])] += 1

                if hash_map[ord(s[l])] > 0:
                    count -=1

                l += 1
            r += 1

        return "" if start_index == -1 else s[start_index : start_index + min_len]
    


s1 = Solution()
print(s1.minimumWindow("ddaaabbca", "abc"))             # Output: "bca"
print(s1.minimumWindow("ADOBECODEBANC", "ABC"))