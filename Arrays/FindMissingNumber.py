class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        missingNum = 0
        for i in range(n):
            if i not in nums:
                return i
        return 

        
obj = Solution()
arr = [3 , 1 , 0]
ans = obj.missingNumber(arr)
print(ans)
