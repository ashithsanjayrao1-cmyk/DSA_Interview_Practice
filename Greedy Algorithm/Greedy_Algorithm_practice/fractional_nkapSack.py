class Item:
    def __init__(self,val,weight):

        self.val = val
        self.weight = weight

class Solution():
    def knaspSack(self,cap,arr):
        arr.sort(key = lambda x: x.val / x.weight, reverse = True)

        n = len(arr)

        total_val = 0.0

        for i in range(n):
            if arr[i].weight <= cap:

                total_val += arr[i].val

                cap -= arr[i].weight

            else:
                total_val += (arr[i].val/arr[i].weight * cap)

                break

        return total_val

s1 = Solution()
items = [Item(60, 10), Item(100, 20), Item(120, 30)]
print(s1.knaspSack(50, items))