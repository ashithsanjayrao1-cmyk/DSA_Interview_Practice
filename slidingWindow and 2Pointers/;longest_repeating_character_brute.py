class Solution():
    def longestRepeating(self,s,k):
        n = len(s)

        max_len = 0

        for i in range(n):

            hash_map = {}

            max_freq = 0
            for j in range(i,n):

                hash_map[s[j]] = hash_map.get(s[j],0) + 1

                max_freq = max(max_freq,hash_map[s[j]])


                length = (j-i+1)

                max_ele = max(hash_map)

                if length - max_freq <= k:
                    max_len = max(max_len,length)

                else:

                    break

        return max_len

s1 = Solution()

print(s1.longestRepeating(s = "BAABAABBBAAA" , k = 2))