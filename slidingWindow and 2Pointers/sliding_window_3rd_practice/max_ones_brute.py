class Soution():
    def maxOnes(self,arr,k):
        n = len(arr)

        max_ones = 0

        for i in range(n):
            count = 0

            for j in range(i,n):

                if arr[j] == 0:
                    count += 1

                if count <= k:
                    length = (j-i+1)
                    max_ones = max(max_ones,length)

                else:
                    break
        return max_ones

s1 = Soution()
print(s1.maxOnes([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0] , k = 3))