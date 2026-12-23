class Solution():

    #we will do binary search on each and every row
    #we will check for mid if its 1 we should find count but mid-high+1
    #After that we will reduce high by mid-1
    #if mid is 0 we move low bu mid+1

    def count_ones(self,arr,x):
        n = len(arr)
        low = 0

        high = n-1


        while low <= high:
            mid = (low+high)//2

            if arr[mid] >= x:

                high = mid-1

            else:
                low = mid+1
        return high
    

    def findRow(self,matrix):
        n = len(matrix)
        m = len(matrix[0])
        count_max = 0
        index = -1

        for i in range(n):
            count_one = m - self.count_ones(matrix[i],1)

            if count_one > count_max:
                count_max = count_one
                index = i

        return index

s1 = Solution()
print(s1.findRow([  [0, 0, 1], [0, 1, 1], [0, 1, 1] ]))