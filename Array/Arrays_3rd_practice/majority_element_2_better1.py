class Solution():
    def majorityElement(self,arr):
        n = len(arr)


        ans = []
        hash_map = {}

        threshold = n //3

        for i in range(n):
            hash_map[arr[i]] = hash_map.get(arr[i],0) + 1


            if hash_map[arr[i]] == threshold+1:
                ans.append(arr[i])

            if len(ans) == 2:
                break

        return ans
s1 = Solution()
print(s1.majorityElement( [1, 1, 1, 2, 2]



))