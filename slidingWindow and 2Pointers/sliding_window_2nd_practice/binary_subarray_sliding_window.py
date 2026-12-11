class Solution():
    def binarySubarrays(self,arr,goal):
        if goal < 0:
            return 0
        n = len(arr)
        curr = 0
        count = 0
        l = 0
        r = 0

        while r < n:


            curr += arr[r]
                
                    

            if curr > goal:

                curr -= arr[l]

                l +=1
            count += (r-l+1)
            r+=1
                

        return count

    def binary(self,arr,goal):
        return self.binarySubarrays(arr,goal) - self.binarySubarrays(arr,goal-1)
s1 = Solution()
print(s1.binary([0, 0, 0, 0, 1] , goal = 0))