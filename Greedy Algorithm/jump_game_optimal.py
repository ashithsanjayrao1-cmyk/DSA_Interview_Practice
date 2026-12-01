class Solution():
    def jumpGame(self,arr):
        n = len(arr)

        jumps = 0
        r = 0
        l = 0


        while r <n-1:

            farthest = 0

            for i in range(l,r+1):

                farthest = max(i+arr[i],farthest)

            l = r+1
            r = farthest

            jumps +=1
        return jumps


s1 = Solution()
print(s1.jumpGame([2, 3, 1, 4, 1, 1, 1, 2]))


