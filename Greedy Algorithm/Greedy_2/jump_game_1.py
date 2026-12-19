class Slution():
    def jumpGame(self,arr):

        n = len(arr)


        max_index = 0


        for i in range(n):

            if i > max_index:
                return False


            max_index = max(max_index,i + arr[i])

        return True

s1 = Slution()
print(s1.jumpGame([3, 2, 1, 0, 4]

))
        