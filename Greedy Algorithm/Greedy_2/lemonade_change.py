class Slution():
    def lemonadeChange(self,bills):
        n = len(bills)

        five = 0

        ten = 0

        twenty = 0

        for i in range(n):

            if bills[i] == 5:
                five += 1

            elif bills[i] == 10:
                if five:

                    ten += 1
                    five -= 1

                else:
                    return False
                

            elif bills[i] == 20:

                if ten and five:

                    twenty += 1

                    ten-=1
                    five -= 1

                elif five >= 3:

                    five -= 3

                    twenty += 1

                else:

                    return False
                

        return True

s1 = Slution()
print(s1.lemonadeChange(bills = [5, 5, 10, 10, 20]))