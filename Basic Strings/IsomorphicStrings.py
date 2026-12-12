#LeetCode ID: 205 Isomorphic Strings
class Solution(object):
    def isIsomorphic(self, s, t):
        s_to_t = {}
        t_to_s = {}
        
        #Adding Values
        for i in range(len(s)):
            if s[i] in s_to_t:
                if s_to_t[s[i]] != t[i]:
                    return False
            if t[i] in t_to_s:
                if t_to_s[t[i]] != s[i]:
                    return False
            s_to_t[s[i]] = t[i]
            t_to_s[t[i]] = s[i]
        return True 
s = "egg"
t = "add"
obj = Solution()
ans = obj.isIsomorphic(s,t)
print(ans)