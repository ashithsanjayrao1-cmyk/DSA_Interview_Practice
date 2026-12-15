class Solution():
    def validParenthseis(self,s):
        n = len(s)

        count = 0



        for i in range(n):

            if s[i] == '(':
                count += 1

            else:
                count-=1


            if count < 0:
                return False
        return count == 0

s1 = Solution()
print(s1.validParenthseis(s = '())()))'))

