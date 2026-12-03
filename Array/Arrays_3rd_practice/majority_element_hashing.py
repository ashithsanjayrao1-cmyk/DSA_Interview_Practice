class Solution():
    def majorityElement(self,arr):
        n = len(arr)

        hash_map = {}


        for i in range(n):

            if arr[i] in hash_map:
                hash_map[arr[i]] += 1

            else:
                hash_map[arr[i]] = 1

        if hash_map[arr[i]] > n//2:
            return arr[i]

s1 = Solution()
print(s1.majorityElement([7, 0, 0, 1, 7, 7, 2, 7, 7]))