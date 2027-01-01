class SOlution():
    def find_distance(self,stalls,dist):
        n = len(stalls)

        last_placed = stalls[0]



        curr_cow = 1

        for i in range(n):
            if stalls[i] - last_placed >= dist:
                curr_cow += 1
                last_placed = stalls[i]

        return curr_cow

    

    def binarySearch(self,arr,k):

        arr.sort()
        n = len(arr)
        low = 1

        high = arr[-1] - arr[0]

        while low <= high:

            mid = (low+high)//2

            finddistance = self.find_distance(arr,mid)

            if finddistance >= k:
                low = mid+1
        

            else:

                high = mid-1

        return high

s1 = SOlution()

print(s1.binarySearch([0,3,4,7,10,9],4))

