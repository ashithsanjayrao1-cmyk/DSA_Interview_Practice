class SOlution():
    def PosNeg(self,arr):

        n = len(arr)

        pos = []
        neg = []


        for i in range(n):
            if arr[i] > 0:
                pos.append(arr[i])

            else:

                neg.append(arr[i])

        p = len(pos)
        ne = len(neg)

        if p < ne:

            for i in range(p):
                arr[2*i] = pos[i]
                arr[2*i+1] = neg[i]

            idx = p*2

            for i in range(p,ne):
                arr[idx] = neg[i]
                idx +=1 

        else:

            for i in range(ne):
                arr[2*i] = pos[i]
                arr[2*i+1] = neg[i]

            idx = ne * 2

            for i in range(ne,p):
                arr[idx] = pos[i]
                idx +=1
        return arr
s1 = SOlution()
print(s1.PosNeg([2, 4, 5, -1, -3, -4,2,2,2,2,2,2,2,2,2,2,2]))
