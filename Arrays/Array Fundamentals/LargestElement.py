class Solution():
    def LargestElement(self , arr):
        LargestEle = arr[0]
        for i in range(len(arr)):
            if arr[i] >= LargestEle:
                LargestEle = arr[i]
        return LargestEle
obj = Solution()
arr = list(map(int,input("Enter elements of the array : ").split()))
ans = obj.LargestElement(arr)
print(ans)
            