class SOlution():
    def maxOnes(self,arr):
        n = len(arr)

        

        maxi = 0
        count = 0


        for i in range(n):

            

            if arr[i] == 1:
                count +=1

                if count > maxi:
                    maxi = count

            else:
                count = 0

        return maxi

s1 = SOlution()
print(s1.maxOnes( [1, 0, 1, 1, 1, 0, 1, 1, 1,1,1,1,1,1,11,1,1,1]))
