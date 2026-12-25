class SOlution():
    def twoSum(self,arr,target):

        n = len(arr)

        hash_map = {}

        for i in range(n):

            curreent_sum = arr[i]
            needed_sum = target - curreent_sum

            if needed_sum in hash_map:

                return[hash_map[needed_sum],i]


            hash_map[curreent_sum] = i


        return [-1,-1]

s1 = SOlution()
print(s1.twoSum([1, 6, 2, 10, 3], target = 7))