class Solution():
    def fourSum(self,arr,target):
        n = len(arr)

        quadra = set()

        for i in range(n):
            for j in range(i+1,n):
                seen = set()
                for k in range(j+1,n):
                    required = -(arr[i]+arr[j]+arr[k] - target)

                    if required in seen:
                        temp = [arr[i],arr[j],arr[k],required]
                        temp.sort()

                        quadra.add(tuple(temp))

                    seen.add(arr[k])
        ans = [list(quad) for quad in quadra]
        return ans
s1 = Solution()
print(s1.fourSum([1, 1, 3, 4, -3], target = 5))

