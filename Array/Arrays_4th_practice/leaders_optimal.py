class SOlution():
    def leaders_optimal(self,arr):

        n = len(arr)

        ans = []

        max_element = float('-inf')

        for i in range(n-1,-1,-1):
            if arr[i] > max_element:
                ans.append(arr[i])
                max_element = arr[i]

        ans.reverse()
        return ans

s1 = SOlution()
print(s1.leaders_optimal([-3, 4, 5, 1, -4, -5]))

