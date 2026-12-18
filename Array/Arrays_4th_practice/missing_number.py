class Solution():
    def missingNumber(self,arr):

        n = len(arr)


        for i in range(n+1):
            floag = 0

            for j in range(n):
                if arr[j] == i:

                    floag +=1

            if floag == 0:
                return i

s1 = Solution()

print(s1.missingNumber([0,2,3,1,4]))