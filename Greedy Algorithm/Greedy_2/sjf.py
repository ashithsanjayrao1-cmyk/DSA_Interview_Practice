class Solution():
    def sjf(self,arr):
        n = len(arr)
        arr.sort()
        t = 0

        waiting_time = 0

        for i in range(n):

            waiting_time = waiting_time + t

            t += arr[i]
            

        return waiting_time/n

s1 = Solution()
print(s1.sjf([4,3,7,1,2]))