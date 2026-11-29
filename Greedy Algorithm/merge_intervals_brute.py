class Solution():
    def merge(self,intervals):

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
                    end = max(end,intervals[j][1])


                else:
                    break

            ans.append([start,end])

        return ans

if __name__ == "__main__":
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    s = Solution()
    print(f"Merged Intervals: {s.merge(intervals)}")