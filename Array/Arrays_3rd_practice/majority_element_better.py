class Solution():
    def majorityElement(self,arr):
        n = len(arr)


        hash_map = {}

        threshold = n//3
        ans = []



        for i in range(n):

            if arr[i] in hash_map:
                hash_map[arr[i]] += 1

            else:
                hash_map[arr[i]] = 1


        for i in hash_map:

            if hash_map[i] > threshold:
                ans.append(i)

        return ans
s1 = Solution()
print(s1.majorityElement([1, 2, 1, 1, 3, 2]))