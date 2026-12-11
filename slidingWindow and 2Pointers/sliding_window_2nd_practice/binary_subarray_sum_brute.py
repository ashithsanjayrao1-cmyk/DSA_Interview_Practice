class Solution():
    def binarySum(self,arr,goal):
        n = len(arr)
        count = 0

        for i in range(n):
            curr = 0

            for j in range(i,n):

                if arr[j] == 1:

                    curr += arr[j]

                if curr == goal:

                    count +=1

                elif curr > goal:
                    break
                

        return count
s1 = Solution()
print(s1.binarySum( [1, 1, 0, 1, 0, 0, 1] , goal = 3))