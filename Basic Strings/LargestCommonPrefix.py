#LeetCode ID :14 Largest Common Prefix
class Solution(object):
    def longestCommonPrefix(self, strs):
        strs.sort()
        if strs == "":
            return ""
        first = strs[0]
        last = strs[-1]
        length = 0
        while (length < len(first) and length < len(last) and first[length] == last[length]):
            length += 1
        return first[:length]
s = ["flower","flow","flight"]
obj = Solution()
ans = obj.longestCommonPrefix(s)
print(ans)