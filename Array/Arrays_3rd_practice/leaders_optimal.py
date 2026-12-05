class Solution():
    def leaders(self,arr):
        n = len(arr)

        ans = []

        maxii = float('-inf')

        for i in range(n-1,-1,-1):

            if arr[i] > maxii:
                maxii = arr[i]

                ans.append(arr[i])
        ans.reverse()
        return ans
s1 = Solution()
print(s1.leaders( [-3, 4, 5, 1, -4, -5]))