class Solution():
    def secondLargest(self,arr):
        n = len(arr)

        largest = arr[0]

        slargest = -1


        for i in range(n):
            if arr[i] > largest:

                slargest = largest

                largest = arr[i]

            elif arr[i] < largest and arr[i] > slargest:
                slargest = arr[i]


        return slargest
    
s1 = Solution()
print(s1.secondLargest([10, 10, 10, 10, 10]))

            
