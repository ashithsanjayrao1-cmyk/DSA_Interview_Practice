class SOlution():
    def count_painters(self,arr,max_time):
        painters = 1
        current_board = 0

        for board in arr:

            if current_board + board > max_time:
                painters += 1
                current_board - board

            else:

                current_board += board
        return painters

    def painters_partiotion(self,arr,k):

        low = max(arr)
        high = sum(arr)


        while low <= high:
            mid = (low+high)//2

            painters = self.count_painters(arr,mid)

            if painters <= k:
                high = mid-1

            else:
                low = mid+1

        return low

s1 = SOlution()
print(s1.painters_partiotion([10, 20, 30, 40], 2))
