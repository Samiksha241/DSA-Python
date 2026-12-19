class Solution():
    def Majority(self, arr):
        n = len(arr)
        count = 0
        element = 0
        CountCheck = 0

        for i in range(n):
            if count == 0:
                element = arr[i]

            if arr[i] == element:
                count += 1

            else:
                count -= 1

        for i in range(n):
            if element == arr[i]:
                CountCheck += 1

        if CountCheck > n//2:
            return element


obj = Solution()
arr = [1, 2, 1, 3, 1, 4, 1]
ans = obj.Majority(arr)
print(ans)
