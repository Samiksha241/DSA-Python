class Solution():
    def Partition(self , arr , low , high):
        pivot = arr[low]
        i = low+1
        j = high
        while(i <= j):
            while i <= high and arr[i] <= pivot:
                i+=1
            while j >= low and arr[j] > pivot:
                j-=1
            if i < j :
                arr[i], arr[j] = arr[j], arr[i]
            
        arr[low], arr[j] = arr[j] , arr[low]
        return j
    def QuickSort(self , arr, low , high):
        if low < high:
            j = self.Partition(arr , low , high)
            self.QuickSort(arr , low , j-1)
            self.QuickSort(arr , j+1 , high)
        return arr
obj = Solution()
arr = list(map(int,input("Enter elements of the array : ").split()))
ans = obj.QuickSort(arr , 0 , len(arr)-1)
print(ans)