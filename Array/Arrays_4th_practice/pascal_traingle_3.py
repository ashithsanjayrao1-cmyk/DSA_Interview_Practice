class Solution():
    def printTriangle(self,row):
        ans_val = 1

        ansRow = [1]


        for i in range(1,row):
            ans_val = ans_val * (row-i)
            ans_val = ans_val // i
            ansRow.append(ans_val)

        return ansRow

    def generateTriangle(self,n):
        ans = []
        for i in range(1,n+1):
            ans.append(self.printTriangle(i))

        return ans

s1 = Solution()
print(s1.generateTriangle(6))