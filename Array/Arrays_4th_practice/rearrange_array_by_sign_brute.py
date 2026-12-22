class Solution():
    def RearrangeArrayBySign(self,arr):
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
print(s1.RearrangeArrayBySign([2, 4, 5, -1, -3, -4]))

