class SOlution():
    def leftRotate(self,arr):

        n = len(arr)

        temp = arr[0]

        for i in range(1,n):

            arr[i-1] = arr[i]

        arr[n-1] = temp

        return arr
s1 = SOlution()



print(s1.leftRotate([1, 2, 3, 4, 5]))

