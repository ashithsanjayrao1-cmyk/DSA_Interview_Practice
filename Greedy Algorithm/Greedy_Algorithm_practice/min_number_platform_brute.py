class Solution():
    def minPlatform(self,arrival,departure):
        n = len(arrival)

        max_count = 1



        for i in range(n):
            count = 0 

            for j in range(n):

                if arrival[i] <= departure[j] and arrival[j] <= departure[i]:

                    count += 1

                max_count = max(max_count,count)

        return max_count


s1 = Solution()
print(s1.minPlatform(arrival = [900, 940, 950, 1100, 1500, 1800] , departure = [910, 1200, 1120, 1130, 1900, 2000]))

