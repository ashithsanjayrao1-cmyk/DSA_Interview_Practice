class Solution():

    def number_of_pages(self,pages,limit):

        n = len(pages)

        curr_page = 0

        student = 1

        for i in range(n):
            if pages[i] + curr_page > limit:
                student += 1

                curr_page = pages[i]

            else:

                curr_page += pages[i]

        return student


    def binarySearch(self,arr,m):
        n = len(arr)

        if m > n:
            return -1

            

        low = max(arr)

        high = sum(arr)


        while low <= high:

            mid = (low+high)//2

            number_pages = self.number_of_pages(arr,mid)

            if number_pages <= m:
                high = mid-1

            else:
                low = mid+1



        return low

s1 = Solution()
print(s1.binarySearch([12, 34, 67, 90], m=2))