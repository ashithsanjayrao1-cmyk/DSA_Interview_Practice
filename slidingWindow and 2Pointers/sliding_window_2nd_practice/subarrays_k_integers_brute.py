class Solution():
    def subarray(self,arr,k):
        n = len(arr)

        count = 0 

        for i in range(n):
            distinct = 0
            seen = set()



            for j in range(i,n):

                if arr[j] not in seen:
                    seen.add(arr[j])
                    distinct +=1
                if distinct == k:
                    count +=1
                elif distinct > k:
                    break

        return count

s1 = Solution()
print(s1.subarray([1, 2, 1, 2, 3], k = 2  ))
