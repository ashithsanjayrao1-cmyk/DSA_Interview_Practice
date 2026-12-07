class Solution():
    def intersection(self,arr1,arr2):
        n = len(arr1)
        m = len(arr2)

        ans = []

        l = 0
        r = 0

        while l < n and r < m:
            if arr1[l] == arr2[r]:
                ans.append(arr1[l])
                l+=1
                r+=1


            elif arr1[l] < arr2[r]:

                l += 1
            else:
                r+=1
        return ans

s1 = Solution()
print(s1.intersection([1,2,3,4,5],[1,2,3]))