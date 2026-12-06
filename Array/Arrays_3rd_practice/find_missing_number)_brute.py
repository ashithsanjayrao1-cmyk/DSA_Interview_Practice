class Solution():
    def findMissingNumber(self,arr):
        n = len(arr)

        for i in range(n+1):
            flag = 0

            for j in range(i,n):
                if arr[j]== i:
                    flag = 1
                    break

            if flag == 0:
                return i
s1 = Solution()
print(s1.findMissingNumber([0, 2, 3, 1, 4]))