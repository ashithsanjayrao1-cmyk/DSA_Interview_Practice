class Solution():
    def leadersArrays(self,arr):
        n = len(arr)

        ans = []

        for i in range(n):
            leaders = True

            for j in range(i+1,n):

                if arr[j] > arr[i]:
                    leaders = False

            if leaders == True:
                ans.append(arr[i])

        return ans
s1 = Solution()
print(s1.leadersArrays([-3, 4, 5, 1, -30, -10]

))
