class Solution():
    def findTime(self,board,painters):

        #we curr_time variable] variable



        #we should return painters

        curr_time = 0

        curr_painter = 1
        n = len(board)

        for i in range(n):

            if board[i] + curr_time > painters:
                curr_painter += 1
                curr_time = board[i]

            else:

                curr_time += board[i]

        return curr_painter
    
    





    def binarySearch(self,arr,k):
        n = len(arr)

        low = min(arr)
        high = sum(arr)


        while low <= high:

            mid = (low+high)//2

            if self.findTime(arr,mid) > k:
                low = mid+1

            else:
                high = mid-1

        return low
s1 = Solution()
print(s1.binarySearch([5, 10, 30, 20, 15], k = 3))
