class Solution():
    def mergeArrays(self,arr1,n,arr2,m):


        arr3 = [0] * (n+m)

        left = 0
        right = 0
        index = 0

        while left < n and right < m:

            if arr1[left] <= arr2[right]:
                arr3[index] = arr1[left]

                index += 1

                left+=1

            else:

                arr3[index] = arr2[right]
                index += 1
                right += 1

        while left < n:

            arr3[index] = arr1[left]
            index+=1
            left+=1


        while right < m:
            arr3[index] = arr2[right]
            index+=1
            right+=1

        arr1[:] = arr3

s1 = Solution()
a1 = [1, 2, 3, 0, 0, 0]
a2 = [2, 5, 6]
s1.mergeArrays(a1, 3, a2, 3)
print(a1)