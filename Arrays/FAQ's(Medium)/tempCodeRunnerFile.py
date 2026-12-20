class Solution(object):
    def rearrangeArray(self, nums):
        n = len(nums)
        temp = [0]*n
        x = 0
        for i in range(n):
            if nums[i] >= 0:
                temp[x] = nums[i]
                x += 2
        x = 1
        for j in range(n):
            if nums[j] < 0:
                temp[x] = nums[j]
                x += 2
        return temp
        
        
obj = Solution()
arr = list(map(int,input("Enter elements of the array : ").split()))
ans = obj.rearrangeArray(arr)
print(ans)