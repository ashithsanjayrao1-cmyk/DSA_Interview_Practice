class SOlution():
    def singleElement(self,arr):
        n = len(arr)

        for i in range(n):
            if i == 0:
                if arr[i] != arr[i+1]:
                    return arr[i]
            elif i == n-1:
                if arr[i] != arr[i-1]:
                    return arr[i]
                
            else:
                if arr[i] != arr[i-1] and arr[i] != arr[i+1]:
                    return arr[i]

        return -1
s1= SOlution()
print(s1.singleElement([1,1,2,2,3,3,5,5,6]))

            