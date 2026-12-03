class SOlution():
    def linearSearch(self,arr,target):
        n = len(arr)
        for i in range(n):

            if arr[i] == target:
                return i
        return -1
s1 = SOlution()

print(s1.linearSearch([2, -4, 4, 0, 10], target = 6))
