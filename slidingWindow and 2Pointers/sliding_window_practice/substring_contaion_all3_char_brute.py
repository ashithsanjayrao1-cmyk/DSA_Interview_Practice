class Solution():
    def substring(self,arr):
        n = len(arr)
        count = 0
        for i in range(n):
            hash_arr = [0] * 3


            for j in range(i,n):

                hash_arr[ord(arr[j])-ord('a')] = 1

                if hash_arr[0] + hash_arr[1] + hash_arr[2] == 3:
                    count += 1

        return count

s1 = Solution()
print(s1.substring("bbacba"))