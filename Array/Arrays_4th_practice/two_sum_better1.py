class Solution():
    def twoSum(self,arr,target):
        n = len(arr)
        arr.sort()

        l = 0
        r = n-1

        while l < r:

            if arr[l] + arr[r] == target:
                return "YES"

            elif arr[l] + arr[r] > target:
                r -= 1

            else:

                l += 1
        return "NO"

s1 =Solution()
print(s1.twoSum([-6, 7, 1, -7, 6, 2], target = 33))