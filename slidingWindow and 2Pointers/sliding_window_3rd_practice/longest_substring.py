class SOlution():
    def longestSubstring(self,s,k):
        n = len(s)


        max_len = 0


        for i in range(n):
            hash_map = {}

            for j in range(i,n):

                hash_map[s[j]] = hash_map.get(s[j],0) + 1


                if len(hash_map) <= k:

                    lenght = (j-i+1)
                    max_len = max(max_len,lenght)

                if len(hash_map) > k:

                    break


        return max_len


s1 = SOlution()
print(s1.longestSubstring(s = "aababbcaacc" , k = 2))
