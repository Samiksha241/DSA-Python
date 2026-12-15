
class Solution():
    def Merge(self, arr, temp, low, mid, high):
        temp = []
        i = low
        j = mid + 1

        while(i <= mid and j <= high):
            if arr[i] <= arr[j]:
                temp.append(arr[i])
                i += 1
            else:
                temp.append(arr[j])
                j += 1

        while(i <= mid):
            temp.append(arr[i])
            i += 1

        while(j <= high):
            temp.append(arr[j])
            j += 1

        for k in range(len(temp)):
            arr[low + k] = temp[k]

    def MergeSort(self, arr, low, high):
        if low >= high:
            return

        mid = (low + high) // 2

        self.MergeSort(arr, low, mid)
        self.MergeSort(arr, mid + 1, high)

        self.Merge(arr, [], low, mid, high)

        return arr


obj = Solution()
arr = [5 , 8 , 1 , 0 , 2]

ans = obj.MergeSort(arr, 0, len(arr) - 1)
print(ans)
