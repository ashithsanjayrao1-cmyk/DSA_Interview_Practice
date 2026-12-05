class SOlution():
    def moveZeroesEnd(self,arr):
        n = len(arr)
        j = -1

        for i in range(n):
            if arr[i] == 0:
                j = i
                break

        if j == -1:
            return arr

        for i in range(j+1,n):

            if arr[i] != 0:
                arr[j],arr[i] = arr[i],arr[j]
                j+=1
        return arr

s1 = SOlution()
print(s1.moveZeroesEnd([0,0,0,0,0]))
                