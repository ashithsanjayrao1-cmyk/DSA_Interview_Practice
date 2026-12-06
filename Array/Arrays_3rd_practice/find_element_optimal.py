class Solution():
    def findMissing(self,arr):
        n = len(arr)

        sum = n*(n+1)//2
        s2 = 0

        for i in range(n):
            s2 += arr[i]
        return sum-s2
s1 = Solution()
print(s1.findMissing([0, 2, 3, 1, 4]))