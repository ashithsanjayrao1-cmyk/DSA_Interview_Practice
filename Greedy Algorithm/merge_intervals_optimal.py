class Solution():
    def merge(self,intervals):

        n = len(intervals)

        intervals.sort()
        ans = []

        for i in range(n):

            if not ans or intervals[i][0] > ans[-1][1]:

                ans.append(intervals[i])

            else:

                ans[-1][1] = max(ans[-1][1],intervals[i][1])

        return ans

s1 = Solution()

intervals = [[1, 3], [2, 6], [8, 9], [9, 11], [8, 10], [2, 4], [15, 18], [16, 17]]

print(s1.merge(intervals))