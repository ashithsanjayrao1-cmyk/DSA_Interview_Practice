class Solution():
    def minimumWindow(self,s,t):
        n = len(s)
        m = len(t)
        min_len = float('inf')

        l = 0
        r = 0
        count = 0

        hash_map = [0]*256

        start_index = -1

        for char in t:
            hash_map[ord(char)] += 1

        while r < n:

            if hash_map[ord(s[r])] > 0:
                count+=1

            hash_map[ord(s[r])] -=1

            while count == m:
                if (r-l+1) < min_len:
                    min_len = min(min_len,(r-l+1))

                    start_index = l

                

                hash_map[ord(s[l])] += 1
                if hash_map[ord(s[l])] > 0:
                    count -= 1

                l +=1
            r +=1 
        if start_index == -1:
            return " "
        return s[start_index:start_index+min_len]

s1 = Solution()
print(s1.minimumWindow('ddaaabbca','abc'))