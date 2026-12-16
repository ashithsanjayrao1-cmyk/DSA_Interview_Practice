class Solution():
    def fruitInABasket(self,arr):

        n = len(arr)

        max_len = 0


        for i in range(n):
            basket = set()


            for j in range(i,n):
                basket.add(arr[j])

                if len(basket) <= 2:

                    length = (j-i+1)

                    max_len = max(max_len,length)

                else:

                    break
        return max_len
s1 = Solution()
print(s1.fruitInABasket([1,2,1]))