class Solution():
    def validParenthsis(self,s):
        n = len(s)

        max_len = 0
        min_len = 0

        for i in range(n):
            if s[i] == '(':
                min_len += 1
                max_len +=1

            elif s[i] == ')':
                min_len -= 1
                max_len -= 1

            else:
                min_len -= 1
                max_len += 1


            if min_len < 0:
                min_len = 0

            if max_len < 0:
                return False

        return min_len == 0

s1 = Solution()
print(s1.validParenthsis(s = '*(()'))