class Solution:
    def maxLen(self, arr):
        prefixMap = {0: -1}
        prefixSum = 0
        maxLen = 0

        for i in range(len(arr)):
            prefixSum += arr[i]

            if prefixSum in prefixMap:
                length = i - prefixMap[prefixSum]
                maxLen = max(maxLen, length)
            else:
                prefixMap[prefixSum] = i

        return maxLen
obj = Solution()
arr = [15, -2, 2, -8, 1, 7, 10, 23]
ans = obj.maxLen(arr)
print(ans)