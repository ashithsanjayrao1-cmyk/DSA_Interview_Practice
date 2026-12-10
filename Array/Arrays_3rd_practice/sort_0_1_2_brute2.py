class Solution():
    def sort012(self,arr):
        n = len(arr)
        temp0 = []
        temp1 = []
        temp2 = []


        for i in range(n):
            if arr[i] == 0:
                temp0.append(arr[i])

            elif arr[i] == 1:
                temp1.append(arr[i])

            else:
                temp2.append(arr[i])


        for i in range(len(temp0)):
            arr[i] = temp0[i]

        for i in range(len(temp0),len(temp0) + len(temp1)):
            arr[i] = temp1[i-len(temp0)]

        for i in range(len(temp0) + len(temp1),n):
            arr[i] = temp2[i-len(temp0) - len(temp1)]

        return arr
s1 = Solution()
print(s1.sort012([1, 0, 2, 1, 0]))