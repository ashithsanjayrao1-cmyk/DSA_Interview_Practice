class SOlution():
    def RearrangeArraysBySign(self,arr):
        n = len(arr)

        pos_index = 0
        neg_index = 1

        ans = [0] * n


        for i in range(n):

            if arr[i] > 0:
                ans[pos_index] = arr[i]
                pos_index += 2

            else:
                ans[neg_index] = arr[i]
                neg_index += 2

        return ans
s1 = SOlution()
print(s1.RearrangeArraysBySign([2, 4, 5, -1, -3, -4]))