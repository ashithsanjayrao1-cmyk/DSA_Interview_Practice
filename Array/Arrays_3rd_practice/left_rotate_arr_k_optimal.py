class Solution():
    def reverse(self,arr,start,end):

        while start < end:

            arr[start],arr[end] = arr[end],arr[start]
            start += 1
            end -=1
        


    def rotate_arr(self,arr,k):
        if not arr:
            return arr

        n = len(arr)

        k = k%n
        if k == 0:
            return arr

        self.reverse(arr,0,k-1)
        self.reverse(arr,k,n-1)
        self.reverse(arr,0,n-1)
  

        return arr

s1 = Solution()
print(s1.rotate_arr([1,2,3,4,5,6],k = 1))
print(s1.rotate_arr([1,2,3,4,5,6],k = 2))
print(s1.rotate_arr([1,2,3,4,5,6],k = 3))
print(s1.rotate_arr([1,2,3,4,5,6],k = 4))
print(s1.rotate_arr([1,2,3,4,5,6],k = 5))
print(s1.rotate_arr([1,2,3,4,5,6],k = 6))
print(s1.rotate_arr([1,2,3,4,5,6],k = 7))
print(s1.rotate_arr([1,2,3,4,5,6],k = 8))
print(s1.rotate_arr([1,2,3,4,5,6],k = 9))