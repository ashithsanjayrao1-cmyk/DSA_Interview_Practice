class Solution():
    def findPlatform(self,arr,dep):

        n = len(arr)

        maxCnt = 1


        for i in range(n):
            count = 0

            for j in range(n):

                if arr[i] <= dep[j] and arr[j] <= dep[i]:

                    count += 1

                maxCnt = max(maxCnt,count)

        return maxCnt


s1 = Solution()
arr = [900, 940, 950, 1100, 1500, 1800]
dep = [910, 1200, 1120, 1130, 1900, 2000]


print(s1.findPlatform(arr,dep))
