class Solution():
    def longest_repeating(self,s,k):
        n = len(s)

        max_len = 0

        max_freq = 0

        hash_map = {}

        l = 0

        r = 0

        while r < n:

            hash_map[s[r]] = hash_map.get(s[r],0) + 1

            max_freq = max(max_freq,hash_map[s[r]])

            length = (r-l+1)

            if length - max_freq > k:

                hash_map[s[l]] -= 1

                l += 1

            if length - max_freq <= k:

                max_len = max(max_len,length)

            r += 1

        return max_len

s1 = Solution()
print(s1.longest_repeating("BAABAABBBAAA" , k = 2

))