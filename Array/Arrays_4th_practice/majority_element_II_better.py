class Solution():
    def majorityElement(self,arr):
        n = len(arr)
        threshold = n//3

        ans = []

        hash_map = {}

        for i in range(n):

            hash_map[arr[i]] = hash_map.get(arr[i],0) + 1



        for key in hash_map:

            if hash_map[key] > threshold:

                ans.append(key)

        return ans

s1 = Solution()

print(s1.majorityElement([1, 2, 1, 1, 3, 2]))
print(s1.majorityElement([1, 1, 1, 2, 2, 2]))




    




