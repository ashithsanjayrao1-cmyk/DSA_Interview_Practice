class Solution():

    def candy(self,ratings):
        n = len(ratings)

        left = [0] * n
        left[0] = 1


        for i in range(1,n):
            if ratings[i] > ratings[i-1]:
                left[i] = left[i-1] +1

            else:
                left[i] = 1

        curr = 1

        total_sum = max(left[n-1],curr)


        for i in range(n-2,-1,-1):
            if ratings[i] > ratings[i+1]:
                curr = curr +1

            else:
                curr = 1

            total_sum = total_sum + max(left[i],curr)

        return total_sum
s1 = Solution()
print(s1.candy([0, 2, 4, 3, 2, 1, 1, 3, 5, 6, 4, 0, 0]))
