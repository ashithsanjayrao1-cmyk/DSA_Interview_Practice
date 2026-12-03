class Solution():
    def majorityElement(self,arr):
        n = len(arr)
        count = 0
        element = None

        for i in range(n):

            if count == 0:
                count = 1
                element = arr[i]


            elif arr[i] == element:
                count +=1
            else:
                count-=1

        count1 = 0


        for i in range(n):
            if arr[i] == element:
                count1+=1

        if count1 > n//2:
            return element

        return -1
s1 = Solution()

print(s1.majorityElement([7, 0, 0, 1, 7, 7, 2, 7, 7]))
