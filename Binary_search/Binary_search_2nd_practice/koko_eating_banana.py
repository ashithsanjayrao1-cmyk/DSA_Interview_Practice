import math
class Solution():
    def calculation(self,arr,hours):
        total_hours = 0

        n = len(arr)



        for i in range(n):
            total_hours += math.ceil(arr[i]/hours)

        return total_hours


    def koko_eating(self,arr,h):
        n = max(arr)

        for i in range(1,n):
            req_time = self.calculation(arr[i],h)

            if req_time <= h:

                return i

s1 = Solution()
print(s1.calculation([7, 15, 6, 3], 8))