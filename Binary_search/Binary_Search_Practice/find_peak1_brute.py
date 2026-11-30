class Solution():
    def findPeak(self,arr):
        n = len(arr)
        peak = 00

        for i in range(n):
            if i == 0:
                if arr[i] > arr[i+1]:
                    return i
                elif i == n-1:
                    return i
                else:
                    if arr[i-1] < arr[i] and arr[i+1] < arr[i]:
                        return i

        return i
    
s1 = Solution()
print(s1.findPeak([1,2,3,4,5]))