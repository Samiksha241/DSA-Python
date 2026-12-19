class Solution():
    def Majority(self, arr):
        n = len(arr)
        freq = dict()
        i = 0
        count = 0
        
        for i in range(n):
            freq[arr[i]] = freq.get(arr[i], 0) + 1
        
        for key, value in freq.items():
            if value > n//2:
                return key


obj = Solution()
arr = [1, 2, 2, 2, 1, 2, 2]
ans = obj.Majority(arr)
print(ans)
