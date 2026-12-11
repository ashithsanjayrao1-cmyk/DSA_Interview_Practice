class Solution():
    def union_two_sorted(self,arr1,arr2):
        n = len(arr1)
        m = len(arr2)

        l = 0
        r = 0

        union_arr = []


        while l < n and r < m:
            if arr1[l] <= arr2[r]:

                if len(union_arr) == 0 or union_arr[-1] != arr1[l]:

                    union_arr.append(arr1[l])
                l += 1

            else:

                if len(union_arr) == 0 or union_arr[-1] != arr2[r]:

                    union_arr.append(arr2[r])



                r += 1


        while l < n:

            if len(union_arr) == 0 or union_arr[-1] != arr1[l]:

                  union_arr.append(arr1[l])
            l += 1

        while r < m:

            if len(union_arr) == 0 or union_arr[-1]!= arr2[r]:
                union_arr.append(arr2[r])
            r +=1 

        return union_arr

s1 = Solution()

print(s1.union_two_sorted([3, 4, 6, 7, 9, 9],[1,5,7,8,8]))
