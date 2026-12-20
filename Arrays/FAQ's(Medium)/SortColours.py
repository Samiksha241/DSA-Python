class Solution(object):
    def sortColors(self, nums):
        n = len(nums)
        count0 = 0
        count1 = 0
        count2 = 0
        for i in range(n):
            if nums[i] == 0:
                count0 += 1
            elif nums[i] == 1:
                count1 += 1
            else:
                count2 += 1
        k = 0
        while(count0 > 0):
            nums[k] = 0
            count0 -= 1
            k+=1
        while(count1 > 0):
            nums[k] = 1
            count1 -= 1
            k+=1
        while(count2 > 0):
            nums[k] = 2
            count2 -= 1
            k+=1
        return nums
        
nums = list(map(int, input("Enter the elements of the array : ").split()))
obj = Solution()
ans = obj.sortColors(nums)
print(ans)