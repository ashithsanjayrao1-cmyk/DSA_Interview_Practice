class Solution():

        def reverse(self,arr,start,end):
            while start < end:
                arr[start],arr[end] = arr[end],arr[start]

                start += 1
                end -=1

        def leftRoates(self,arr,k):
            n = len(arr)


            k = k%n

            if k == 0:
                return arr


            self.reverse(arr,0,k-1)
            self.reverse(arr,k,n-1)
            self.reverse(arr,0,n-1)


            return arr
s1 = Solution()

print(s1.leftRoates([3, 4, 1, 5, 3, -5], k = 8))