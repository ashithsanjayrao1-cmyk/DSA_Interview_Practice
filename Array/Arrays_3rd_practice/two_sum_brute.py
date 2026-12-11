class SOlution():
    def twoSum(self,arr,target):
        n = len(arr)

        for i in range(n):
            for j in range(i+1,n):

                
                if arr[i] + arr[j] == target:
                    return [i,j]

        return -1
s1 = SOlution()
print(s1.twoSum([-6, 7, 1, -7, 6, 2], target = 3))