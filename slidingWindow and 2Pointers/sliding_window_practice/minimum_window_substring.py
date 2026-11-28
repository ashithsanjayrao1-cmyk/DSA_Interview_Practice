class Solution():
    def minimumWindow(self,arr,t):
        n = len(arr)

        m = len(t)

        start_idx = -1

        min_len = float('inf')

        

        for i in range(n):
            hash_arr = [0] * 256
            count = 0

            for char in t:
                hash_arr[ord(char)] += 1


            for j in range(i,n):

                char_idx = ord(arr[j])


                if hash_arr[char_idx] > 0:
                    count += 1

                hash_arr[char_idx] -= 1


                if count == m:

                    length = (j-i+1)

                    if length < min_len:

                        min_len = length
                        start_idx = i

                    break
        if start_idx == -1:
            return ""

        return arr[start_idx: start_idx + min_len]

s1 = Solution()
print(s1.minimumWindow("ADOBECODEBANC", "ABC"))