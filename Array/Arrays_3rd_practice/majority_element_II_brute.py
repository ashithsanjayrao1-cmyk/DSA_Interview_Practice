class Solution():
    def majorityElement(self,arr):
        n = len(arr)
        ans = []


        for i in range(n):

            if arr[i] in ans:
                continue
            count = 0

            for j in range(i+1,n):

                if arr[i] == arr[j]:
                    count += 1
        

            if count >= n//3:
                ans.append(arr[i])

        return ans 

s1 = Solution()
print(s1.majorityElement([1, 2, 1, 1, 3, 2, 2]))
