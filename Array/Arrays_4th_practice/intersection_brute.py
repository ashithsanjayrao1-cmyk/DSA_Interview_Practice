class Solution():
    def intersectionTwo(self,arr1,arr2):
        n1 = len(arr1)
        n2 = len(arr2)

        ans = []

        i = 0
        j = 0

        while i < n1 and j < n2:

            if arr1[i] == arr2[j]:
                ans.append(arr1[i])

                i += 1
                j += 1

            elif arr1[i] < arr2[j]:
                i += 1

            else:

                j += 1
        return ans
s1 = Solution()
print(s1.intersectionTwo([1, 2, 2, 3, 5],[1, 2, 7]))