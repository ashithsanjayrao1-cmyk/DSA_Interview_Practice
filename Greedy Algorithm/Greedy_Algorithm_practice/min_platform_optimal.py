class Solution():
    def minimumPlatform(self,arrival,departure):
        n = len(arrival)

        arrival.sort()
        departure.sort()

        count = 0

        max_count = 0

        i = 0
        j = 0

        while i < n:


            if arrival[i] <= departure[j]:

                count += 1
                i +=1
            else:

                count -= 1
                j += 1

            max_count = max(max_count,count)

        return max_count
s1 = Solution()
print(s1.minimumPlatform( [900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]))

