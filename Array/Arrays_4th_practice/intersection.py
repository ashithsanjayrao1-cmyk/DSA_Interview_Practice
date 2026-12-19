class Solution():
    def intersectionTwoSorted(self,arr1,arr2):

        n1 = len(arr1)
        n2 = len(arr2)

        hash_map = {}


        for i in range(n1):

                if arr1[i] not in hash_map:
                    hash_map[arr1[i]] = 1

        for i in range(n2):

             if arr2[i] not in hash_map:
                  hash_map[arr2[i]] = 1

        ans = []
        for key in hash_map:
             ans.append(key)


             
        return ans
s1 = Solution()
print(s1.intersectionTwoSorted([1, 2, 2, 3, 5], [1, 2, 7]

))

