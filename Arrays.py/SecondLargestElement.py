class Solution():
    def SecondLargestElement(self , arr):
        LargestEle = arr[0]
        SecondLargest = float('-inf')
        for i in range(1,len(arr)):
            if arr[i] == LargestEle:
                SecondLargest = LargestEle
            elif arr[i] > LargestEle:
                SecondLargest = LargestEle
                LargestEle = arr[i]
            elif arr[i] < LargestEle and arr[i] > SecondLargest:
                SecondLargest = arr[i]
        return SecondLargest
obj = Solution()
arr = list(map(int,input("Enter the elements of the array : ").split()))
ans = obj.SecondLargestElement(arr)
print(ans)