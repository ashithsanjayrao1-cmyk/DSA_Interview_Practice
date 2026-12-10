class Solution():
    def func(self,weights,capacity):

        current_day = 1
        current_weight = 0

        n = len(weights)

        for i in range(n):
            if current_weight + weights[i] > capacity:
                current_day += 1

                current_weight = weights[i]

            else:
                current_weight += weights[i]

        return current_day





 
    def linearSearch(self,weights,days):
        n = len(weights)

        low = max(weights)
        high = sum(weights)


        for i in range(low,high+1):

            calculation =  self.func(weights,i)

            if calculation <= days:
                return i

        return -1
s1 = Solution()
print(s1.linearSearch(weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5))
