class Solution():
    def merge_two_sorted(self,arr1,arr2):

        n = len(arr1) - len(arr2)

        m = len(arr2)

        left = 0

        right = 0

        ans = [0] * (n+m)

        index = 0

        while left < n and right < m:

            if arr1[left] <= arr2[right]:

                ans[index] = arr1[left]

                left += 1
                index += 1

            else:

                ans[index] = arr2[right]

                right += 1
                index += 1

        while left < n:
            ans[index] = arr1[left]

            left += 1
            index += 1

        while right < m:
            ans[index] = arr2[right]
            right += 1
            index += 1

        for i in range(n+m):
            arr1[i] = ans[i]

        return arr1

s1 = Solution()
print(s1.merge_two_sorted([-5, -2, 4, 5, 0, 0, 0], [-3, 1, 8]))

        

