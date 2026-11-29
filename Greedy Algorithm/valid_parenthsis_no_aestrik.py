class Solution():
    def isValidParenthseis(self,s:str):

        count = 0

        for char in s:

            if char == '(':
                count += 1

            else:
                count -=1

            if count < 0:
                return False

        return count == 0

s1 = Solution()
print(s1.isValidParenthseis("(()())"))  # True
print(s1.isValidParenthseis("())("))    # False (cnt becomes -1 at index 2)
print(s1.isValidParenthseis("(()"))