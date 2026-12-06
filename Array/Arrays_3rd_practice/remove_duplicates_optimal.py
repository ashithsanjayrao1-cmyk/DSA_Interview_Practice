class Solution():
    def removeDuplicates(self,arr):
        n = len(arr)
        n = len(arr)
        l = 0

        for r in range(n):



            if arr[r] !=  arr[l]:
                arr[l+1] = arr[r]
                l += 1

        return l+1

s1 = Solution()
print(s1.removeDuplicates([-30, -30, 0, 0, 10, 20, 30, 30]))

        