class Solution(object):
    def removeDuplicates(self, nums):
        n = len(nums)
        temp = []
        temp.append(nums[0])
        for i in range(n-1):
            j = i+1
            if nums[i] != nums[j]:
                temp.append(nums[j])
                
        k = len(temp)
        for i in range(k):
            nums[i] = temp[i]
        return k


obj = Solution()
nums = [0, 0, 1, 1, 2]
ans = obj.removeDuplicates(nums)
print()
