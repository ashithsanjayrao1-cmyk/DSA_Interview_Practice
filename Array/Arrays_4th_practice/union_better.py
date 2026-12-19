class Solution():
    def union(sellf,arr1,arr2):
        n1 = len(arr1)
        n2 = len(arr2)

        st = set()

        for i in range(n1):
            st.add(arr1[i])

        for i in range(n2):
            st.add(arr2[i])

        sorted_st = sorted(st)


        union_arr = []

        for i in st:

            union_arr.append(i)

        return union_arr
s1 = Solution()
print(s1.union([1, 2, 3, 4, 5], [1, 2, 7]))