class Solution():
    def majortiyElement(self,arr):
        n = len(arr)
        count0 = 0
        count1 = 0

        el1 = None

        el2 = None


        for i in range(n):

            if count0 == 0 and arr[i] != el2:

                count0 = 1

                el1 = arr[i]

            elif count1 == 0 and arr[i] != el1:

                count1 = 1

                el2 = arr[i]

            elif el1 == arr[i]:

                count0 += 1

            elif el2 == arr[i]:
                count1+=1

            else:

                count0 -= 1

                count1 -= 1


        v_count = 0

        m_count = 0
        ans = []

        for i in range(n):

            if arr[i] == el1:
                v_count += 1

            elif arr[i] == el2:
                m_count += 1

        if v_count  > n//3:
            ans.append(el1)
        if m_count > n//3:
            ans.append(el2)

        return ans
s1 = Solution()
print(s1.majortiyElement([1, 1, 1, 2, 2, 2]))