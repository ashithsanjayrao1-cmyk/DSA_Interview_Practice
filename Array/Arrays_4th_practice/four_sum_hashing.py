class Solution():
    def fourSum(self,arr,target):

        n = len(arr)

        quadraplets = set()

        for i in range(n):

            for j in range(i+1,n):

                seen = set()

                for k in range(j+1,n):

                    needed = target-(arr[i]+arr[j]+arr[k]) 


                    if needed in seen:

                        temp = [arr[i],arr[j],arr[k],needed]

                        temp.sort()

                        quadraplets.add(tuple(temp))

                    seen.add(arr[k])


        ans = [list(quadra) for quadra in quadraplets]

        return ans

s1 = Solution()


print(s1.fourSum([1, -2, 3, 5, 7, 9], target = 7))



                    