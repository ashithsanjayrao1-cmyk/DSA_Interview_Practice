class SOlution():
    def majorityElement(self,arr):
        n = len(arr)
        threshold = n//3
        ans = []

        for i in range(n):

            if arr[i] in ans:
                continue

            count = 0

            for j in range(i,n):

                if arr[i] == arr[j]:

                    count+=1


            if count > threshold:
                ans.append(arr[i])

                if len(ans) == 2:
                    break




        return ans

s1 = SOlution()
print(s1.majorityElement([1, 2, 1, 1, 3, 2, 2]))