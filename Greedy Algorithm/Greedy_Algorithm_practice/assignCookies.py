class Solution():
    def AssignCookies(self,students,cookie):

        students.sort()
        cookie.sort()

        n = len(students)
        m = len(cookie)



        l = 0

        r = 0


        while l<n and r<m:

            if students[l] <= cookie[r]:
                r+=1
            l+=1

        return r

s1 = Solution()
print(s1.AssignCookies([1, 2, 3] , cookie = [1, 1]))
