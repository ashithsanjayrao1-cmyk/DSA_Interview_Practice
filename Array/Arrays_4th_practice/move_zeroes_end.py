class Solution():
    def moveZeroesEnd(self,arr):

        n = len(arr)


        temp = []


        for i in range(n):
            if arr[i] != 0:
                temp.append(arr[i])



        for i in range(len(temp)):
            arr[i] = temp[i]


        for i in range(len(temp),n):
            arr[i] = 0 


        return arr
s1 = Solution()
print(s1.moveZeroesEnd([0,1,4,0,5,2]))