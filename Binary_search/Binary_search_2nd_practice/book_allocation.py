class Solution():
    def numberOfPages(self,pages,pageLimit):
        curr_page = 0
        n = len(pages)

        student = 1



        for i in range(n):

            if pages[i] + curr_page > pageLimit:

                student += 1
                curr_page = pages[i]

            else:

                curr_page += pages[i]



        return student

    def binarySearch(self,arr,m):
        low = max(arr)
        high = sum(arr)


        while low <= high:

            mid = (low+high)//2


            no_of_pages = self.numberOfPages(arr,mid)

            if no_of_pages <= m:
                high = mid-1

            else:
                low = mid+1

        return low

    
s1 = Solution()
print(s1.binarySearch([12, 34, 67, 90], 2))