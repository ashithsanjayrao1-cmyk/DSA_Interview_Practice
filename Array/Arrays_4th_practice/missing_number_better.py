class Solution():
    def missingNumber(self,arr):
        hash_map = {}

        n = len(arr)

        for i in range(n):

            hash_map[arr[i]] = hash_map.get(arr[i],0)+1

        for i in range(n+1):

            if hash_map.get(i,0) == 0:

                return i

s1 = Solution()
print(s1.missingNumber([0,2,3,1,4]))