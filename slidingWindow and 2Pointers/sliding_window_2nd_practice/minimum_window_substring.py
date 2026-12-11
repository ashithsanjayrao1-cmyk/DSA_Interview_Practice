class Solution():
    def minimumWindow(self,s,t):
        min_len = float('inf')

        n = len(s)
        m = len(t)

        start_idx = -1


        if m > n or m == 0:
            return " "


        for i in range(n):

            hash_map = [0]*256

            for char in t:
                hash_map[ord[char]] += 1

            count = 0

            for j in range(i,n):
                char_idx = ord(s[j])

                if hash_map[ord(s[j])] > 0:
                    count += 1
                hash_map[ord[j]] -= 1


                if count == m:

                
                    len = j-i+1
                    if len < min_len:
                        min_len = min(min_len,len)

                        start_idx = i
                    break
                if start_idx == -1:
                    return ""

                return s[start_idx:start_idx+min_len]