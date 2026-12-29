class Solution():
    def repeating_missing(self,arr):
        n = len(arr)

        hash_map = [0] *(n+1)

        missing = -1
        repeating = -1


        for i in range(n):

            hash_map[arr[i]] += 1


        for i in range(1,n+1):

            if hash_map[i] == 2:
                repeating = i

            elif hash_map[i] == 0:

                missing = i

            if repeating != -1 and missing != -1:
                break


        return [repeating,missing]


s1 = Solution()
print(s1.repeating_missing([3, 5, 4, 1, 1]))

