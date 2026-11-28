class SOlution():
    def binarySearch(self,arr,x):

        n = len(arr)
        low = 0
        high = n-1
        ans = n


        while low <= high:
            mid = (low+high)//2

            if arr[mid] >= x:
                ans = mid
                high = mid-1
                
            else:
                low = mid+1


        return ans

    def count_max_ones(self,arr,n,m):

        count_max = 0
        index = -1


        for i in range(n):
            count_ones = m - self.binarySearch(arr[i],1)

            if count_ones > count_max:
                count_max = count_ones
                index = i

        return index


    
s1 = SOlution()
matrix = [
    [0, 0, 1, 1],
    [0, 1, 1, 1],
    [1, 1, 1, 1],
    [0, 0, 0, 0]
]
print(s1.count_max_ones(matrix, 4, 4))