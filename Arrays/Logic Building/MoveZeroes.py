class Solution(object):
    def moveZeroes(self, nums):
        n = len(nums)
        j = 0
        zerocount = 0
        for i in range(n):
            if nums[i] != 0:
                nums[j] = nums[i]
                j+=1
        for i in range(j,n):
            nums[i] = 0
            j+=1
        return nums
obj = Solution()
arr = [0 , 0 , 2 , 3 , 0]
ans = obj.moveZeroes(arr)
print(ans)
        