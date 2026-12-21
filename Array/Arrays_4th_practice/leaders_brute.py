class SOlution():
    def leaders_inArrays(self,arr):
        n = len(arr)

        ans = []

        for i in range(n):

            leader = True


            for j in range(i+1,n):

                if arr[i] <= arr[j]:
                    leader = False
                    break

            if leader == True:
                ans.append(arr[i])

        return ans

s1 = SOlution()
print(s1.leaders_inArrays([1, 2, 5, 3, 1, 2]))
        
