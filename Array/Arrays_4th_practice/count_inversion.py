class Solution():
    def merge_sort(self,arr,low,high):

        count = 0

        if low >= high:
            return count


        mid = (low+high)//2

        count += self.merge_sort(arr,low,mid)

        count += self.merge_sort(arr,mid+1,high)


        count += self.merge(arr,low,mid,high)

        return count
    


    def merge(self,arr,low,mid,high):

        temp = []

        left = low 

        right = mid+1

        count = 0


        while left <= mid and right <= high:

            if arr[left] <= arr[right]:

                temp.append(arr[left])

                left += 1

            else:

                temp.append(arr[right])

                count += (mid-left+1)

                right += 1


        while left <= mid:

            temp.append(arr[left])

            left +=1 

        while right <= high:

            temp.append(arr[right])

            right += 1


        for i in range(len(temp)):
            arr[low+i] = temp[i]

        return count
    


s1 = Solution()
arr = [2, 3, 7, 1, 3, 5]
ans = s1.merge_sort(arr, 0, len(arr) - 1)               # <-- fix 4: save the returned count
print(ans)