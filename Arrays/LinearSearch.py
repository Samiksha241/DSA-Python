class Solution():
    def LinearSearch(self , arr , target):
        for i in range(len(arr)):
            if arr[i] == target:
                return i
        return -1
obj = Solution()
arr = list(map(int,input("Enter the elements of the array : ").split()))
target = int(input("Enter the target : "))
ans = obj.LinearSearch(arr , target)
print(ans)