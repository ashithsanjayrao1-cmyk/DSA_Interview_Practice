class Solution():
    def removeDuplictes(self,arr):
        n = len(arr)


        i = 0

        for j in range(n):

            if arr[j] != arr[i]:
                arr[i+1] = arr[j]

                i +=1

        return i + 1

s1 = Solution()
print(s1.removeDuplictes([0,0,3,3,5,6]))