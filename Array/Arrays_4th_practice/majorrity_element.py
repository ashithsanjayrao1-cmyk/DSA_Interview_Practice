class Solution():
    def majorityElement(self,arr):
        n = len(arr)

        hash_map = {}

        threshold = n/2


        for i in range(n):
            hash_map[arr[i]] = hash_map.get(arr[i],0) + 1

        for i in range(len(hash_map)):

            if hash_map[arr[i]] >= threshold:
                return arr[i]

        return -1

s1 = Solution()
print(s1.majorityElement([-1, -1, -1, -1]))

            

