class SOlution():
    def countStudent(self,pages,limit):

        n = len(pages)
        curr_page = 0
        student = 1


        for i in range(n):

            if curr_page + pages[i] > limit:

                student += 1
                curr_page = pages[i]

            else:
                curr_page += pages[i]

        return student


    def findPages(self,arr,m):
        n = len(arr)

        if m > n:
            return -1

        low = max(arr)
        high = sum(arr)

        while low <= high:
            mid = (low+high)//2

            pages = self.countStudent(arr,mid)

            if pages <= m:
                high = mid-1

            else:
                low = mid+1

        return low
s1 = SOlution()
print(s1.findPages( [12, 34, 67, 90], m=2))