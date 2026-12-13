class Solution(object):
    def frequencySort(self, s):
        freq = {}
        res = ""
        for ch in s:
            freq[ch] = freq.get(ch , 0) + 1
        new_dict = sorted(freq.items() , key = lambda x : x[1] , reverse = True)
        for i in new_dict:
            res += i[0]*i[1]
        return res
        #print(new_dict)
obj = Solution()
ans = obj.frequencySort("tree")
print(ans)