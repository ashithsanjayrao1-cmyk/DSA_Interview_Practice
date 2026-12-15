class Solution():
    def validParenthesis(self,s,index,count):

        n = len(s)


        if count < 0:
            return False


        if index == n:
            return count == 0



        if s[index] == '(':
            return self.validParenthesis(s,index+1,count+1)

        if s[index] == ')':

            return self.validParenthesis(s,index+1,count-1)

        return self.validParenthesis(s,index+1,count+1) or self.validParenthesis(s,index+1,count-1) or self.validParenthesis(s,index+1,count)


s1 = Solution()
print(s1.validParenthesis(s = '*(()',index=0,count=0))

        

