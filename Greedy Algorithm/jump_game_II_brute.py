class Solution():
    def jump(self,index,arr):

        n = len(arr)

        if index >= n-1:
            return 0
        

        mini = float('inf')

        for i in range(1,arr[index]+1):

            mini = min(mini,1 + self.jump(index+i,arr))

        return mini

s1 = Solution()
print(s1.jump(0, [2, 3, 1, 4, 1, 1, 1 ,2]))