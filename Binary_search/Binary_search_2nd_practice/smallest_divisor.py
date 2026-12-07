import math
class Solution():
    def calculate_sum(self,arr,d):
        total = 0

        for i in arr:
            total += math.ceil(i/d)

        return total

    def smallDivisor(self,arr,threshold):
        low = 1
        high = max(arr)
        ans = -1

        while low<=high:
            mid = (low+high)//2

            ssss =  self.calculate_sum(arr,mid)

            if ssss <= threshold:
                ans = mid
                high = mid-1
                

            else:
                low = mid+1

        return ans
s1 = Solution()
print(s1.smallDivisor([8,4,2,3],10))