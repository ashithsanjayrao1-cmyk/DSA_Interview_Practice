class Solution():
    def validParenthsis(self,s):

        n = len(s)
        min = 0
        mmax = 0

        for i in range(n):


            if s[i] == '(':
                min+=1 
                mmax +=1

            elif s[i] == ')':

                min = min-1

                mmax = mmax-1

            else:

                min = min-1
                mmax = mmax+1

        if min < 0:

            min = 0

        if mmax < 0:
            return False

        return min == 0

s1 = Solution()
print(s1.validParenthsis("(*))"))

            

            