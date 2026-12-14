class Solution():
    def reversePairs(self,arr):
        n = len(arr)

        counr = 0

        for i in range(n):
            for j in range(i+1,n):
                if arr[i] > 2 * arr[j]:
                    counr += 1
        return counr
s1 = Solution()
print(s1.reversePairs( [5, 4, 4, 3, 3]))