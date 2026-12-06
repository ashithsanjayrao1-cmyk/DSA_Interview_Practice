class Solution():
    def lemonadeChange(self,arr):
        n = len(arr)

        five = 0
        ten = 0
        twent = 0


        for i in range(n):

            if arr[i] == 5:
                five+=1

            elif arr[i] == 10:

                if five:
                    ten +=1
                    five -= 1
                else:
                    return False
                


            else:

                if ten and five:

                    ten-=1
                    five-=1
                    twent +=1

                
                elif five >= 3:
                    twent +=1
                    five-=3

                
                else:
                    return False

        return True

s1 = Solution()
print(s1.lemonadeChange([5, 5, 10, 10, 20]))
