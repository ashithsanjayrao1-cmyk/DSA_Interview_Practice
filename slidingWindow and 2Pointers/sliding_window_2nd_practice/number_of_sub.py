class Solution():
    def number_of_substring(self,s):
        n = len(s)
        hash_map = [0]*3

        l = 0

        count = 0

        founr = 0

        for r in range(n):
            idx = ord(s[r]) - ord('a')
            if hash_map[idx] == 0:
                count +=1


            hash_map[idx] +=1

            while count == 3:
                founr +=(n-r)

                left_idx = ord(s[l]) - ord('a')
                hash_map[left_idx] -= 1
                if hash_map[left_idx] == 0:
                    count -=1

                l +=1
        return founr

s1 = Solution()
print(s1.number_of_substring("abcba"))