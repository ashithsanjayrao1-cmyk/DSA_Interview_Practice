class Solution():
    def mergeIntervals(self,intervals):
        n = len(intervals)

        intervals.sort()
        ans = []

        for i in range(n):

            start = intervals[i][0]
            end = intervals[i][1]


            if ans and end <= ans[-1][1]:

                continue

            for j in range(i+1,n):

                if intervals[j][0] <= end:
                    end = max(intervals[j][1],end)

                else:
                    break

            ans.append([start,end])

        return ans
s1 = Solution()

print(s1.mergeIntervals( [[1,4],[4,5]]))