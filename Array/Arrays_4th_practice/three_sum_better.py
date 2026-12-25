class Solution():
    def threeSum(self,arr):
        n = len(arr)
        hash_map = {}
        unique_triplets = set()


        for i in range(n):
            seen = set()

            for j in range(i+1,n):

                needed = -(arr[i]+arr[j])


                if needed in seen:
                    temp = [arr[i],arr[j],needed]

                    temp.sort()

                    unique_triplets.add(tuple(temp))

                seen.add(arr[j])

        ans = [list(triplets) for triplets in unique_triplets]

        return ans

s1 = Solution()
print(s1.threeSum([2, -2, 0, 3, -3, 5]))