class Solution():
    def rearrangearr(self,arr):
        n = len(arr)

        pos = []
        neg = []

        for i in range(n):

            if arr[i] > 0:
                pos.append(arr[i])

            else:
                neg.append(arr[i])


        for i in range(n//2):

            arr[2*i] = pos[i]
            arr[2*i+1] = neg[i]

        return arr

s1 = Solution()
print(s1.rearrangearr( [-4, 4, -4, 4, -4, 4]))