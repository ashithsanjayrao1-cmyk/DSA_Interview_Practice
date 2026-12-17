class SOlution():
    def cacukation(self,board,time):
        n = len(board)


        curr_painter = 1

        curr_board = 0

        for i in range(n):

            if board[i] + curr_board > time:
                curr_painter += 1
                curr_board = board[i]

            else:
                curr_board += board[i]

        return curr_painter

    def findLargest(self,boards,k):

        low = max(boards)
        high = sum(boards)

        mid = (low+high)//2


        if self.cacukation(boards,mid) <= k:
            high = mid-1

        else:
            
            low = mid+1

        return low
s1 = SOlution()
print(s1.findLargest([1, 8, 11, 3],10))
    