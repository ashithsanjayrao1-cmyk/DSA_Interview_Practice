class Solution():
    def threeSum(self,arr):
        n = len(arr)

        unique_triplets = set()


        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n):
                    if arr[i]+arr[j]+arr[k] == 0:
                        temp = [arr[i],arr[j],arr[k]]

                        temp.sort()

                        unique_triplets.add(tuple(temp))

        ans = [list(triplets) for triplets in unique_triplets]


        return ans
s1 = Solution()
print(s1.threeSum([2, -2, 0, 3, -3, 5]))
                        