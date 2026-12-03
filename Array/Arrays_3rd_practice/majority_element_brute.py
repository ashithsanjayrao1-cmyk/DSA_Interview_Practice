class SOlutoion():
    def majorityElement(self,arr):
        n = len(arr)

        majority = -1

        for i in range(n):

            count = 0

            for j in range(i,n):

                if arr[i] == arr[j]:
                    count +=1


            if count > n//2:
                return arr[i]

s1 = SOlutoion()
print(s1.majorityElement([7, 0, 0, 1, 7, 7, 2, 7, 7]))
                


            