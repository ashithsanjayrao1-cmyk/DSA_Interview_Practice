class Solution():
    def medianTwoSorted(self,arr1,arr2):

        n1 = len(arr1)
        n2 = len(arr2)

        n = n1 + n2

        ind2 = n//2

        ind1 = ind2 - 1

        count = 0

        i = 0

        j = 0



        ind1_ele = -1

        ind2_ele = -1



        while i < n1 and j < n2:
            if arr1[i] < arr2[j]:
                if count == ind1:

                    ind1_ele = arr1[i]

                if count == ind2:

                    ind2_ele = arr1[i]

                count += 1
                i += 1

            else:

                if count == ind1:

                    ind1_ele = arr2[j]

                if count == ind2:

                    ind2_ele = arr2[j]

                count += 1
                j += 1

        while i < n1:

            if count == ind1:
                ind1_ele = arr1[i]

            if count == ind2:
                ind2_ele = arr1[i]

            count +=1 
            i +=1

        while j < n2:

            if count == ind1:
                ind1_ele = arr2[j]

            if count == ind2:
                ind2_ele = arr2[j]

            count +=1 
            j +=1



        if n % 2 == 1:

            return float(ind2_ele)

        else:

            return (ind1_ele+ind2_ele)/2.0

s1 = Solution()
print(s1.medianTwoSorted(arr1 = [2, 4, 6], arr2 = [1, 3, 5]))