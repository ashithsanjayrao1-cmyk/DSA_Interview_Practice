class Solution():

    def secondLargest(self,arr):
        n = len(arr)

        largest = arr[0]
        slargest = float('-inf')

        for i in range(n):

            if arr[i] >= largest:

                slargest = largest

                largest = arr[i]

            elif arr[i] < largest and arr[i] > slargest:
                slargest = arr[i]

        if slargest == float('-inf'):
            return -1

        else:
            return slargest
        


s1 = Solution()
print(s1.secondLargest( [7, 7, 2, 2, 10, 10, 10]))