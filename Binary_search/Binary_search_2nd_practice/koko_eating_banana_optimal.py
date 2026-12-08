import math
class SOlutio():
    def calculation(self,arr,h):
        n = len(arr)
        total_hours = 0

        for i in range(n):
            total_hours += math.ceil(arr[i]/h)

        return total_hours

    def koko_eating_banana(self,arr,h):
        n = len(arr)

        low = 1
        high = max(arr)

        while low <= high:
            mid = (low+high)//2

            bananas = self.calculation(arr,mid)

            if bananas <= h:
                high = mid-1

            else:
                low = mid+1

        return low
s1 = SOlutio()
print(s1.koko_eating_banana([7, 15, 6, 3], h = 8))