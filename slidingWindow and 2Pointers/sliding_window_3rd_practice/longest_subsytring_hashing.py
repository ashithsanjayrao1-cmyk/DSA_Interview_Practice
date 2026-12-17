class SOlution():
    def largestRepeating(self,s):


        n = len(s)

        max_len = 0

        for i in range(n):
            hash_arr = [0] * 256


            for j in range(i,n):


                
                if hash_arr[ord(s[j])] == 1:
                    break
                length = (j-i+1)


                max_len = max(max_len,length)

                hash_arr[ord(s[j])] = 1

        return max_len
s1 = SOlution()
print(s1.largestRepeating( "abcddabac"))