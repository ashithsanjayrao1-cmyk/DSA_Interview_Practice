class Solutionn():
    def maxConsecutive1(self,arr,k):
        n = len(arr)
        max_len = 0

        for i in range(n):

            count = 0

            for j in range(i,n):
                if arr[j] == 0:
                    count +=1

                if count <= k:
                    max_len = max(max_len,(j-i+1))

                else:
                    break

        return max_len

s1 = Solutionn()

print(s1.maxConsecutive1([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0] , k = 3))

