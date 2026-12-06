class Solution():
    def longestRepeating(self,s,k):
        n = len(s)
        max_len = 0

        for i in range(n):
            hash_map = [0] * 26
            freq = 0

            for j in range(i,n):
                idx = ord(s[j]) - ord('A')
                hash_map[idx] += 1
                freq = max(freq,hash_map[idx])

                chnages = (j-i+1) - freq

                if chnages <= k:

                    max_len = max(max_len,(j-i+1))

                else:
                    break

        return max_len

s1 = Solution()

print(s1.longestRepeating(s = "ABCDEF",k = 1))

