class Solution():
    def reverse_pairs(self, arr):                           
        if not arr:
            return 0
        return self.merge_sort(arr, 0, len(arr) - 1)
    
    def merge_sort(self,arr,low,high):

        n = len(arr)

        count = 0

        if low >= high:
            return count

        mid = (low + high) //2

        count+= self.merge_sort(arr,low,mid)

        count += self.merge_sort(arr,mid+1,high)

        count+= self.count_pairs(arr,low,mid,high)

        self.merge(arr,low,mid,high)

        return count
    


    def merge(self,arr,low,mid,high):

        n = len(arr)

        ans = []

        left = low

        count = 0

        right = mid+1


        while left <= mid and right <= high:

            if arr[left] <= arr[right]:


                ans.append(arr[left])

                left += 1

            else:

                ans.append(arr[right])
                right += 1

        while left <= mid:

            ans.append(arr[left])
            left += 1

        while right <= high:

            ans.append(arr[right])

            right += 1


        for i in range(len(ans)):

            arr[low+i] = ans[i]

        return arr


    def count_pairs(self,arr,low,mid,high):

        count = 0

        right = mid+1


        for i in range(low,mid+1):

            while right <= high and arr[i] > 2* arr[right]:

                right += 1

            count += (right - (mid+1))
        return count


s1 = Solution()
s1 = Solution()
print(s1.reverse_pairs([6, 4, 1, 2, 7]))                    # Output: 3
print(s1.reverse_pairs([1, 3, 2, 3, 1]))                    # Output: 2
print(s1.reverse_pairs([-5, -5])) 



    
