class Meeting:
    def __init__(self,start,end,position):
        self.start = start
        self.end = end
        self.position = position

class Solution():
    def maxMeeting(self,start,end,n):

        meeting = []

        for i in range(n):
            meeting.append(Meeting(start[i],end[i],i+1))

        meeting.sort(key = lambda x:(x.end,x.position))

        ans =[]


        count = 1

        free_time = meeting[0].end

        ans.append(meeting[0].position)

        for i in range(1,n):
                if meeting[i].start > free_time:
                    count += 1


                    free_time = meeting[i].end

                    ans.append(meeting[i].position)

        return count

s1 = Solution()
print(s1.maxMeeting([1, 3, 0, 5, 8, 5] , end = [2, 4, 6, 7, 9, 9], n = 6))
    