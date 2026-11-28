class Solution():
    def minimumWindow(self,s,t):
        n = len(s)
        m = len(t)

        start_idex = -1

        min_len = float('inf')

        hash_arr = [0]*256

        l = 0
        r = 0
        count = 0

        for char in t:
            hash_arr[ord(char)] += 1

        while r < n:

            if hash_arr[ord(s[r])] > 0:
                count += 1

            hash_arr[ord(s[r])]-=1

            while count == m:
                lenght = r - l+1

                if lenght < min_len:
                    min_len = lenght

                    start_idex = l

                hash_arr[ord(s[l])] += 1

                if hash_arr[ord(s[l])] > 0:
                    count -=1 

                l+=1


            r +=1 

        if start_idex == -1:
            return ""
        return s[start_idex: start_idex+min_len]


s1 = Solution()
print(s1.minimumWindow("ADOBECODEBANC", "ABC"))
