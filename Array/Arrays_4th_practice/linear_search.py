class Solution():
    def linearSearch(self,arr,target):
        n = len(arr)

        for i in range(n):
            if arr[i] == target:
                return i

        return -1

s1 = Solution()
print(s1.linearSearch([2,3,4,5,3],1))


