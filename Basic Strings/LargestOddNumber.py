#LeetCode ID : 1903
class Solution(object):
    def largestOddNumber(self, num):

        n = len(num)
        for i in range(0, n):
            if num[-i-1] in ("1", "3", "5", "7", "9"):
                return num[0:n-i]
            
        return ""

obj = Solution()
ans = obj.largestOddNumber("40229")
print(ans)
