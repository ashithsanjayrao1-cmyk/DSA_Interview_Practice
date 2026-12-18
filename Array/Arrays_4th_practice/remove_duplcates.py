class Solution():
    def removeDuplicates(self,arr):

        n = len(arr)



        hash_map = {}

        for i in range(n):

            if arr[i] not in hash_map:
                hash_map[arr[i]] = 1


            else:
                continue

        idx = 0

        for key in hash_map:
            arr[idx] = key
            idx +=1

        return arr[:idx]
    

s1 = Solution()
print(s1.removeDuplicates([0, 0, 3, 3, 5, 6]))