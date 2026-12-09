class Solution():
    def twoSum(self,arr,target):
        n = len(arr)

        hash_map = {}


        l = 0
        r = n-1

        arr.sort()

        while l < r:
            if arr[l] + arr[r] == target:
                return [l,r]

            elif arr[l] + arr[r] < target:

                hash_map[arr[l]] = l

                l +=1
            else:

                hash_map[arr[r]] = r
                r -=1

        return arr

s1 = Solution()
print(s1.twoSum( [1, 6, 2, 10, 3], target = 7))

        