class Solution():
    def fruitInBasket(self,arr):
        max_len = 0
        n = len(arr)

        for i in range(n):
            basket = set()

            for j in range(i,n):

                basket.add(arr[j])

                if len(basket) > 2:
                    break
                else:
                    length = (j-i+1)
                    max_len = max(max_len,length)


        return max_len

s1 = Solution()

print(s1.fruitInBasket([1, 2, 3, 2, 2]))
                    