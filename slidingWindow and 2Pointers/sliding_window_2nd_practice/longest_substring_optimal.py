class Solution():
    def longestSubstring(self,s):
        n = len(s)

        l = 0
        r = 0
        max_len = 0 
        hash_arr = [-1] * 256


        while r < n:

            if hash_arr[ord(s[r])] != -1:

                if hash_arr[ord(s[r])] >= l:


                    l = hash_arr[ord(s[r])] + 1

            length = r-l+1
            max_len = max(max_len,length)

            hash_arr[ord(s[r])] = r

            r += 1

        return max_len
s1 = Solution()

print(s1.longestSubstring('cadbzabcd'



                          
            