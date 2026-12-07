class SOlution():
    def unionSorted(self,arr1,arr2):
        n = len(arr1)
        m = len(arr2)

        st = set()

        for i in range(n):
            st.add(arr1[i])

        for j in range(m):
            st.add(arr2[j])

        sorted_st = sorted(st)

 
        return sorted_st
    


s1 = SOlution()
print(s1.unionSorted([1, 2, 3, 4, 5],[1, 2, 7]))