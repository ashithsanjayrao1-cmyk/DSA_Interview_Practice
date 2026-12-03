class Solution():
    def leftRotate(self,arr,k):
        n = len(arr)

        k = k%n

        if k%n == 0:
            return arr


        temp = []

        for i in range(k):
            temp.append(arr[i])

        for i in range(k,n):
            arr[i-k] = arr[i]

        for i in range(k):
            arr[n-k+i] = temp[i]

        return arr

s1 = Solution()
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 1))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 2))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 3))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 4))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 5))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 6))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 7))
print(s1.leftRotate( [1, 2, 3, 4, 5, 6], k = 8))


