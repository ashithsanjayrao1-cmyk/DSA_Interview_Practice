class Solution():
    def findMisiisng(self,arr):
        n = len(arr)

        hash_map = [0] * (n+1)

        for i in range(n):
            hash_map[arr[i]] = 1

        
        for i in range(n+1):

            if hash_map[i] == 0:

                return i
s1 = Solution()
print(s1.findMisiisng([0, 2, 3, 1, 4]))

            
