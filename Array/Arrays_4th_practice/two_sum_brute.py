class SOlution():
    def twoSum(self,arr,target):
        n = len(arr)
        temp = []
        unique_set = set()

        for i in range(n):

            for j in range(i+1,n):
                if arr[i] + arr[j] == target:

                    return [i,j]

       

            

s1 = SOlution()
print(s1.twoSum([1, 6, 2, 10, 3], target = 7))