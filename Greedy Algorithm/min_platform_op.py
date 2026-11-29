class SOlution():
    def minPlatform(self,arrival,departure):

        n = len(arrival)

        arrival_copy = arrival.copy()
        departure_copy = departure.copy()


        arrival_copy.sort()
        departure_copy.sort()
        maxCount = 0

        i = 0
        count = 0 

        j = 0

        while i < n:
            if arrival[i] <= departure[j]:
                count += 1

                i += 1
            else:

                count -= 1
                j += 1

            maxCount = max(maxCount,count)

        return maxCount

s1 = SOlution()

arr = [900, 940, 950, 1100, 1500, 1800]
dep = [910, 1200, 1120, 1130, 1900, 2000]
print(s1.minPlatform(arr,dep))
