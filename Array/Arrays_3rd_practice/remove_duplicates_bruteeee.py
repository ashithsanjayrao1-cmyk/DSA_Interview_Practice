class Solutioon():
    def removeDuplicates(self,arr):
        n = len(arr)
        st = set()

        for i in range(n):
            st.add(arr[i])

        # sorted_arr = sorted(st)

        index = 0

        for it in st:
            arr[index] = it
            index += 1

        return index

s1 = Solutioon()

print(s1.removeDuplicates([0, 0, 3, 3, 5, 6]))
