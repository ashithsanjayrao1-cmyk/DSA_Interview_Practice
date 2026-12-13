class Solution():
    def countSum(self,arr,max_sum):
        n = len(arr)

        subarrays = 1

        current_arr = 0

        for num in arr:
            if current_arr + num > max_sum:

                subarrays += 1
                current_arr = num
            else:
                current_arr += num

        return subarrays


    def splitArrays(self,arr,k):

        low = max(arr)
        high = sum(arr)

        while low <= high:
            mid = (low+high)//2

            if self.countSum(arr,mid) <= k:

                high = mid-1

            else:

                low = mid+1
        return low


s1 = Solution()
print(s1.splitArrays([7, 2, 5, 10, 8], k=2))