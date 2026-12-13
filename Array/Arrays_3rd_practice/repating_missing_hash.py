class Solution():
    def findRepeatingMissing(self,arr):
        n = len(arr)

        hash_arr = [0] * (n+1)


        repeating = -1
        missing = -1


        for i in arr:
            hash_arr[i] += 1


        for i in range(1,n+1):
            if hash_arr[i] == 2:
                repeating = i
            elif hash_arr[i] == 0:
                missing = i


            if repeating == -1 and missing == -1:
                break


        return [repeating,missing]

s1 = Solution()
print(s1.findRepeatingMissing( [3, 5, 4, 1, 1]

))
