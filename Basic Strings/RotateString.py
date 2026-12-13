#LeetCode ID : 796
class Solution(object):
    def rotateString(self, s, goal):
        new_s = s + s
        if not goal in new_s:
            return False
        return True
obj = Solution()
ans = obj.rotateString("aabbcc" , "bca")
print(ans)