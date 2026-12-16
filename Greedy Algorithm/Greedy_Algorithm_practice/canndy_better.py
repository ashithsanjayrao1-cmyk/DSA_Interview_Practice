class Solution():
    def candy(self,arr):
        n = len(arr)

        left = [0] * n


        left[0] = 1


        for i in range(1,n):
            if arr[i] > arr[i-1]:
                left[i] = left[i-1] + 1

            else:
                left[i] = 1


        curr =1

        total_sum = max(left[n-1],curr)


        for i in range(n-2,-1,-1):
            if arr[i] > arr[i+1]:
                curr = curr +1

            else:
                curr = 1

            total_sum = max(total_sum + max(left[i],curr))


        return total_sum
 