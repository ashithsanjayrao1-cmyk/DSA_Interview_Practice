class Solution():
    def longestSubstring(self,s):

        n = len(s)

        max_len = 0

        for i in range(n):
            hash_map = [0] * 256

            for j in range(i,n):
                if hash_map[ord(s[j])] == 1:
                    break
                

                length = j-i+1

                max_len = max(max_len,length)
