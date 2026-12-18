class Solution():
    def leftShift(self,arr,k):
        n = len(arr)\


        if n == 0:
            return arr

        k = k%n
        if k == 0:
            return arr
        

        temp = []

        for i in range(k):
            temp.append(arr[i])

        for i in range(k,n):

            arr[i-k] = arr[i]


        for i in range(n-k,n):

            arr[i] = temp[i-(n-k)]



        return arr

s1 = Solution()

print(s1.leftShift([1,2,3,4,5,6],2))