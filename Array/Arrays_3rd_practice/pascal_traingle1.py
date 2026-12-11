class Solution():
    def pascalTriangle(self,n,r):



        res = 1

        for i in range(r):
            res = res*(n-i)
            res = res//(i+1)


        return res




        
s1 = Solution()
print(s1.pascalTriangle(4,2))