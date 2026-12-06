class Solution():
    def longestRepeating(self,arr,k):
        n = len(arr)

        max_len = 0


        for i in range(n):
            hash_map = [0] * 26

            max_frq = 0

            for j in range(i,n):
                idx = ord(arr[j]) - ord('A')

                hash_map[idx] += 1
                max_frq = max(max_frq,hash_map[idx])

                changes = (j-i+1) - max_frq

                if changes <= k:
                    max_len = max(max_len,j-i+1)

                else:
                    break

        return