class Item:
    def __init__(self,value,weight):

        self.val = value

        self.wt = weight

class Solution():

    def fractionalKnapsack(self,val,wt,capacity):

        n = len(val)

        arr = []

        for i in range(n):
            new_item = Item(val[i],wt[i])

            arr.append(new_item)


        arr.sort(key = lambda x: x.val / x.wt, reverse= True)

        total_val = 0.0

        for i in range(n):

            if arr[i].wt <= capacity:
                total_val += arr[i].val
                capacity -= arr[i].wt

            else:
                total_val += (arr[i].val / arr[i].wt)* capacity
                break
        return total_val

s1 = Solution()
print(s1.fractionalKnapsack(val = [60,100,120], wt = [10,20,30], capacity = 50))

        

        