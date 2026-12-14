#LeetCode ID : 796
class Solution(object):
    def rotateString(self, s, goal):
        if len(s) > len(goal) or len(goal) > len(s):
            return False
        new_s = s + s
        if not goal in new_s:
            return False
        return True
obj = Solution()
ans = obj.rotateString("aabbcc" , "bca")
print(ans)