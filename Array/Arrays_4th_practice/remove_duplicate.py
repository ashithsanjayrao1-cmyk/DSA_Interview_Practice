class Solution():
    def removeDuplicates(self,arr):
        n = len(arr)


        l = 0

        r = l+1

        ans = []




        while r < n:
            if arr[l] == arr[r]:
                r +=1 

            else:
                ans.append(arr[l])

                l = r 

                r+=1


        ans.append(arr[l])
        


        return ans

s1 = Solution()
print(s1.removeDuplicates([0,0,3,3,5,6]))