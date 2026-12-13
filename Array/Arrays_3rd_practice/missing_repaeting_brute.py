class Solution():
    def findMissing(self,arr):
        n = len(arr)
        missing = -1
        repeating = -1

        for i in range(1,n+1):
            count = 0

            for j in range(n):

                if arr[j] == i:
                    count +=1

            if count == 2:
                repeating = i
            elif count == 0:
                missing = i
                

        return [repeating,missing]

s1 = Solution()
print(s1.findMissing([3, 5, 4, 1, 1]))

