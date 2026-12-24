class Solution:
    def longestSubarray(self, nums, k):
        prefixMap = {0:-1}
        prefixSum = 0
        length = 0
        req = 0
        maxlen = 0
        for i in range(len(nums)):
            prefixSum = prefixSum + nums[i]
            req = prefixSum - k
            if req in prefixMap:
                length = i - prefixMap[req]
            if prefixSum not in prefixMap:
                prefixMap[prefixSum] = i
            if maxlen < length:
                maxlen = length
        return maxlen

obj = Solution()
nums = [1, -1, 1, -1, 1]
k = 1
ans = obj.longestSubarray(nums , k)
print(ans)
            
            
            