class Solution:
    def twoSum(self, nums, target):
        hashmap = {}
        complement = 0
        n = len(nums)
        for i in range(n):
            complement = target - nums[i]
            if complement in hashmap:
             return [hashmap[complement], i]
            hashmap[nums[i]] = i
            
            
            
       
obj = Solution()
nums = list(map(int,input("Enter array elements : ").split()))
target = int(input("Entern the target : "))
arr = obj.twoSum(nums , target)
print(arr)                
        