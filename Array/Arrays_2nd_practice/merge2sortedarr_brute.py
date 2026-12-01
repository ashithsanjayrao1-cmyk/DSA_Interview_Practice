class Solution():
    def mergeTwoArrays(self,arr1,arr2,n,m):

        arr3 = [0]*(n+m)

        left = 0
        right = 0

        index = 0

        while left < n and right < m:

            if arr1[left] <= arr2[right]:
                arr3[index] = arr1[left]
                left+=1 
                index+=1
            else:
                arr3[index] = arr2[right]
                right += 1
                index+=1

        while left < n:
            arr3[index] = arr1[left]
            index+=1
            left+=1

        while right < m:
        
            arr3[index] = arr2[right]
            index+=1
            right+=1

        for i in range(n+m):
            if i < n:
                arr1[i] = arr3[i]
            # else:

            #     arr2[i-n] = arr3[i]

        return arr1
    
s1 = Solution()
print(s1.mergeTwoArrays([-5, -2, 4, 5, 0, 0, 0],[-3, 1, 8],4,3))
