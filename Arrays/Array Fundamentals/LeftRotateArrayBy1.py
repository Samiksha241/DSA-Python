class Solution():
    def Rotate(self , arr):
        temp = arr[0]
        n = len(arr)
        new_arr = [0]*n
        for i in range(n-1):
            new_arr[i] = arr[i+1]
        new_arr[n-1] = temp
        for j in range(n):
            arr[j] = new_arr[j]
        return arr
obj = Solution()
arr = [1 , 2 , 3 , 4 ]
ans = obj.Rotate(arr)
print(ans)