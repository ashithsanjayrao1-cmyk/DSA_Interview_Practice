class Solution():
    def cowWePlace(self,stalls,dist,k):
        n = len(stalls)

        cow_placed = 1

        last_placed = stalls[0]


        for i in range(1,n):

            if stalls[i] - last_placed >= dist:
                cow_placed += 1
                last_placed = stalls[i]


            if cow_placed >= k:

                return True
        return False


    def aggressiveCows(self,stalls,k):
        stalls.sort()

        max_dist = stalls[-1] - stalls[0]

        for dist in range(1,max_dist + 1):

            if self.cowWePlace(stalls,dist,k) == True:
                continue

            else:

                return dist - 1
        return max_dist

s1 = Solution()
print(s1.aggressiveCows( k = 4, stalls = [0, 3, 4, 7, 10, 9]))

            