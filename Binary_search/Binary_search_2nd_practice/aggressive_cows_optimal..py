class SOlution():
    def canwePlace(self,stalls,dist,k):
        n = len(stalls)

        last_places_stall = 0

        cow_placed = 1


        for i in range(n):
            if stalls[i] - last_places_stall >= dist:

                cow_placed += 1

                last_places_stall = stalls[i]

            if cow_placed >= k:
                return True
        return False


    def binarySearch(self,stalls,k):
        low = 1
        high = stalls[-1] - stalls[0]

        while low <= high:
            mid = (low+high)//2

            if self.canwePlace(stalls,mid,k):
                low = mid+1

            else:
                high = mid-1

        return high

s1 = SOlution()
print(s1.binarySearch(k = 4, stalls= [0, 3, 4, 7, 10, 9]))