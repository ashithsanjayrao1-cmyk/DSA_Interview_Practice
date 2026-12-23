class Solution():
    def pascalTriangle(self,n,r):

        res = 1


        for i in range(r):
            res = res * (n-i)
            res = res // (i+1)

        return res

    def pascal1(self,r,c):
        return self.pascalTriangle(r-1,c-1)


s1 = Solution()
print(s1.pascal1(4,2))