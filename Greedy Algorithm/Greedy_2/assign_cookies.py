class SOlution():
    def assignCookies(self,student,cookie):

        student.sort()
        cookie.sort()
        n1 = len(student)
        n2 = len(cookie)




        i = 0
        j = 0
        count = 0

        while i < n1 and j < n2:
            if cookie[i] >= student[j]:
                count += 1

                i += 1
                j += 1

            else:

                j += 1


        return count
s1= SOlution()
print(s1.assignCookies(student = [4, 5, 1] , cookie = [6, 4, 2]

))
