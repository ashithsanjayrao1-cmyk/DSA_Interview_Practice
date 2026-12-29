class Solution():
    def repeating_missing(self,arr):
        n = len(arr)

        repeating = -1

        missing = -1

        for i in range(n+1):

            count = 0

            for j in range(n):
                if arr[j] == i:
                    count +=1


            if count == 2:

                repeating = i

            elif count == 0:

                missing = i


        if repeating == -1 and missing == -1:
            return [-1,-1]

        return [repeating,missing]

s1 = Solution()
print(s1.repeating_missing([1, 2, 3, 6, 7, 5, 7]))