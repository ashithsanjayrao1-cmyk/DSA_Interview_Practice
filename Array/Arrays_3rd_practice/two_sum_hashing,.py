class Solution():
    def twoSum(self,arr,target):
        n = len(arr)
        hash_map = {}

        for i in range(n):
            current_sum = arr[i]

            need_sum = target - current_sum

            if need_sum in hash_map:
                return[hash_map[need_sum],i]

            hash_map[current_sum] = i
s1 = Solution()

print(s1.twoSum( [-6, 7, 1, -7, 6, 2], target = 3))