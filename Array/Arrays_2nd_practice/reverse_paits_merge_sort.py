class Solution():
    def merge_sort(self,arr,low,high):

        count = 0
        if low >=  high:
            return count
        

        mid = (low+high)//2

        count += self.merge_sort(arr,low,mid)
        count += self.merge_sort(arr,mid+1,high)
        count += self.count_paits(arr,low,mid,high)
        self.merge(arr,low,mid,high)

        return count


    def merge(self,arr,low,mid,high):
        left = low
        right = mid+1
        temp = []

        while left <= mid and right <= high:

            if arr[left] <= arr[right]:
                temp.append(arr[left])
                left += 1
            else:

                temp.append(arr[right])
                right+=1

        while left <= mid:
            temp.append(arr[left])
            left+=1
        while right <= high:
            temp.append(arr[right])

            right+=1

        for i in range(len(temp)):
            arr[low+i] = temp[i]

    def count_paits(self,arr,low,mid,high):
        right = mid+1
        count = 0

        for i in range(low,mid+1):
            while right <= high and arr[i] > 2*arr[right]:
                right += 1

            count += right-(mid+1)

        return count

    def reverse_pairs(self,arr):
        return self.merge_sort(arr,0,len(arr)-1)
    
s1 = Solution()
print(s1.reverse_pairs(([6, 4, 1, 2, 7])))