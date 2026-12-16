class Solution():
    def mergeArarys(self,arr1,arr2):
        n = len(arr1)
        m = len(arr2)

        left = n-1 
        right = 0

        while left >= 0 and right < m:

            if arr1[left] > arr2[right]:
                arr1[left],arr2[right] = arr2[right],arr1[left]

                left -= 1
                right += 1
            else:
                break


        for i in range(m):

            arr1[n+i] = arr2[i]

        arr1.sort()

        return arr1
s1 = Solution()
print(s1.mergeArarys([-5, -2, 4, 5, 0, 0, 0], [-3, 1, 8]))