class solution():
    def insert_intervals(self,intervals,newIntervals):
        res = []

        n = len(intervals)

        i = 0

        while i < n and intervals[i][1] < newIntervals[0]:
            res.append(intervals[i])
            i +=1

        while i < n and intervals[i][0] <= newIntervals[1]:

            newIntervals[0] = min(newIntervals[0],intervals[i][0])
            newIntervals[1] = max(newIntervals[1],intervals[i][1])

            i +=1
        res.append(newIntervals)

        while i < n:
            res.append(intervals[i])

            i +=1
        return res
s1 = solution()
print(s1.insert_intervals(intervals = [[1, 3] , [6, 9]] , newIntervals = [2, 5]))