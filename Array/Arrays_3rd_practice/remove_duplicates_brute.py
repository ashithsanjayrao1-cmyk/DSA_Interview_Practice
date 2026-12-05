class Solution():
    def removeDuplicates(self,arr):
        n = len(arr)

        hash_map = {}

        for i in range(n):

            if arr[i] not in hash_map:
                hash_map[arr[i]] = 1

        idx = 0

        for k in hash_map:
            arr[idx] =k
            idx +=1

        return idx


s1 = Solution()
arr = [1, 1, 2, 2, 2, 3, 3]
k = s1.removeDuplicates(arr)
print(k, arr[:k])

