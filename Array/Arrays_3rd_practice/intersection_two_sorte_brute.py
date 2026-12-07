class Solution():
    def intersection(self,arr1,arr2):


        n = len(arr1)
        m = len(arr2)

        ans = []

        vis = [0] * m

        for i in range(n):
            for j in range(m):

                if arr1[i] == arr2[j] and vis[j]==0:
                    ans.append(arr1[i])
                    vis[j] = 1

                elif arr2[j] > arr1[i]:
                    break



        return ans
s1 = Solution()
print(s1.intersection([1,2,2,3,5],[1,2,7]))