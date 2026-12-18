class Solution():
    def moveZeroesEnd(self,arr):

        l = -1


        n = len(arr)

        for i in range(n):
            if arr[i] == 0:
                l = i
                break
            

        if l == -1:
            return arr


        r = l+1


        while r < n:

            if arr[r] == 0:
                r +=1
                

            if arr[r] != 0:
                arr[l],arr[r] = arr[r],arr[l]

                l += 1
            r +=1


        return arr
s1 = Solution()
print(s1.moveZeroesEnd([0, 1, 4, 0, 5, 2]))


