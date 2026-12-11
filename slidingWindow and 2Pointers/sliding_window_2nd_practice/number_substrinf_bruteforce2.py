class Solution():
    def number_of_substrings(self,s):
        n = len(s)

        count = 0


        for i in range(n):
            hash_map = {'a':1,'b':1,'c':1}

            found = 0

            for j in range(i,n):

                idx = s[j]
                

                if hash_map[idx] == 1:
                    hash_map[idx] -=1

                    found +=1

                if found == 3:
                    count +=1

        return count

s1 = Solution()
print(s1.number_of_substrings("abcba"

))
