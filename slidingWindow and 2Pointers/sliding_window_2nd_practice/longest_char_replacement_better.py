class Solution():
    def longestRepeating(self,s,k):
        n = len(s)
        l = 0 
        r = 0
        max_len = 0
        max_freq = 0
        hash_map = [0] * 26

        while r<n:

            idx = ord(s[r]) - ord('A')
            hash_map[idx] += 1
            max_freq = max(max_freq,hash_map[idx])

            lenght = (r-l+1)
            changes = lenght - max_freq

            if changes <= k:
                max_len = max(max_len,lenght)

            else:
                left_idx = ord(s[l]) - ord('A')
                hash_map[left_idx] -= 1
                l+=1
            r+=1

        return max_len
s1 = Solution()
print(s1.longestRepeating("AABABBA" , k = 1))