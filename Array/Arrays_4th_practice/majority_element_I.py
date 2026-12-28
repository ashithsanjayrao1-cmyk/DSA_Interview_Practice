class Solution():
    def majorityElement(self,arr):
        n = len(arr)

        count = 0

        ele = None

        for i in range(n):

            if count == 0:

                count = 1

                ele = arr[i]

            elif arr[i] == ele:
                count +=1 

            else:
                count -= 1



        v_count = 0

        for i in range(n):

            if arr[i] == ele:
                v_count += 1

        if v_count > n//2:
            return ele

        return -1


s1 = Solution()
print(s1.majorityElement([1,1,1,2,3,4,2,2,1,1,1]))

