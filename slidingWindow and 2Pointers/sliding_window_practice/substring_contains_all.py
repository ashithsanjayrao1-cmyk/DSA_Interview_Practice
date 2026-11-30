class SOlution():
    def substring(self,arr):
        n = len(arr)

        count = 0


        last_seen = [-1,-1,-1]

        min_index = float('inf')




        for i in range(n):

            char_index = ord(arr[i]) - ord('a')
            last_seen[char_index] = i

            if last_seen[0] != -1 and last_seen[1]!= -1 and last_seen[2]!=-1:
                min_index = min(last_seen[0],last_seen[1],last_seen[2])
                count += (min_index+1)

        return count

s1 = SOlution()
print(s1.substring("bbacba"))
        