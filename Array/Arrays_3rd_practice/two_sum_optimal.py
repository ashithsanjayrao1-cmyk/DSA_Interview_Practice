class Solution():
    def twoSum(self,arr,target):
        n = len(arr)

        left = 0
        right = n-1


        arr.sort()

        while left < right:
            if arr[left] + arr[right] == target:
                return "Yes"
            elif arr[left] + arr[right] < target:
                left +=1 

            else:
                right -=1

                

        return "No"

s1 = Solution()

s1 = print(s1.twoSum( [1, 3, 5, -7, 6, -1], target = 0))