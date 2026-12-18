class Solution():
    def Intersection(self, nums1, nums2):
        temp = list()
        i = 0
        j = 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                i += 1
            elif nums1[i] > nums2[j]:
                j += 1
            elif nums1[i] == nums2[j]:
                temp.append(nums1[i])
                i += 1
                j += 1
        return temp


obj = Solution()
nums1 = [1, 2, 2, 2, 3]
nums2 = [2, 3, 4]
ans = obj.Intersection(nums1, nums2)
print(ans)
