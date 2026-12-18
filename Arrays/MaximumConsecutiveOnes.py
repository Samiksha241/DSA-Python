class Solution():
    def MaxConsecutiveOne(self, arr):
        count_one = 0
        maxcount = 0
        for i in arr:
            if i == 1:
                count_one += 1
            else:
                count_one = 0
            maxcount = max(maxcount, count_one)
        return maxcount
obj = Solution()
arr = list(map(int, input("Enter the array of binary elements : ").split()))
ans = obj.MaxConsecutiveOne(arr)
print(ans)
            