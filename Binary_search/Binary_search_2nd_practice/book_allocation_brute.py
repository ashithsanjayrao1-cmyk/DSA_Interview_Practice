class Solution():
    def bookAllocation(self,arr,pageLimit):

        curr_page = 0
        student = 1

        for book in arr:

            if curr_page + book > pageLimit:
                student += 1
                curr_page = book
            else:
                curr_page += book

        return student

    def findPages(self,arr,n,m):
        if m > n:
            return -1




        low = max(arr)
        high = sum(arr)

        for i in range( low,high+1):

            if self.bookAllocation(arr,i) <= m:

                return i
        return -1
s1 = Solution()
print(s1.findPages([12, 34, 67, 90], n = 4, m=2))

