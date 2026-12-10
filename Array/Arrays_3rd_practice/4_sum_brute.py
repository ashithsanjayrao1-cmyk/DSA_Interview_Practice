class Solution():
    def fourSum(self,arr,target):
        n = len(arr)
        set_data = set()

        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n):
                    for l in range(k+1,n):
                        if arr[i] + arr[j] + arr[k] + arr[l] == target:
                            temp = [arr[i],arr[j],arr[k],arr[l]]
                            temp.sort()
                            set_data.add(tuple(temp))

        ans = [list(quadraplets) for quadraplets in set_data]

        return ans
s1 = Solution()
print(s1.fourSum([1, 1, 3, 4, -3], target = 5))