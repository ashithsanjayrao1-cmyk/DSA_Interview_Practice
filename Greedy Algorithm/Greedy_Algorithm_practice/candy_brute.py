class SOlution():
    def candy(self,arr):
        n = len(arr)

        left = [0] * n

        right = [0]* n


        left[0] = 1

        right[n-1] = 1


        for i in range(1,n):

            if arr[i] > arr[i-1]:

                left[i] = left[i-1] +1

            else:

                left[i] = 1

        for i in range(n-2,-1,-1):

            if arr[i] > arr[i+1]:

                right[i] = right[i+1] + 1

            else:
                right[i] = 1

        max_sum = 0


        for i in range(n):
            max_sum += max(left[i],right[i])

        return max_sum

s1 = SOlution()
print(s1.candy( [1, 0, 5]

))