class Solution():
    def majorityElement(self,arr):
        n = len(arr)

        threshold = (n//3)+1
        ans = []

        hash_map = {}

        for i in range(n):
            hash_map[arr[i]] = hash_map.get(arr[i],0) + 1

            if hash_map[arr[i]] == threshold:
                ans.append(arr[i])

        return ans
s1 = Solution()
print(s1.majorityElement([1, 1, 1, 1, 2, 3, 2, 3]))




