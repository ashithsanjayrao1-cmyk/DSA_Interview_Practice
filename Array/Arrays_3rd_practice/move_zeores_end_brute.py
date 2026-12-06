class Solution():
    def moveZeroesEnd(self,arr):
        n = len(arr)
        temp = []

        for i in range(n):
            if arr[i] != 0:
                temp.append(arr[i])

        lentemp = len(temp)


        for i in range(lentemp):
            arr[i] = temp[i]

        for i in range(lentemp,n):
            arr[i] = 0


        return arr


s1 = Solution()
print(s1.moveZeroesEnd([0, 0, 0, 1, 3, -2]))