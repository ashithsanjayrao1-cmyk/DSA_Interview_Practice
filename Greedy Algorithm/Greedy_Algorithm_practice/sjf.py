class Solution():
    def sjf(self,bt):

        wt = 0
        st = 0

        bt.sort()

        n = len(bt)

        for i in range(n):

            wt = wt+st
            st = st + bt[i]

        return wt//n
s1 = Solution()
print(s1.sjf([1,2,3,4]))