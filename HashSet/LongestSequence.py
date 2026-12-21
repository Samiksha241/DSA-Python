class Solution(object):
    def longestConsecutive(self, nums):
        nums = set(nums)
        countStart = 0
        count = 0
        maxCount = 0
        for num in nums:
            count = 0
            if num - 1 not in nums:
                countStart = num
                count = 1
                while countStart + 1 in nums:
                    count += 1
                    countStart += 1
            if maxCount < count:
                maxCount = count
        return maxCount
obj = Solution()
#nums = list(map(int,input("Enter the array elements : ").split()))
ans = obj.longestConsecutive([1,0,1,2])
print(ans)
        