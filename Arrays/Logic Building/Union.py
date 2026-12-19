class Solution():
    def Intersection(self, nums1, nums2):
        temp = list()
        i = 0
        j = 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                if nums1[i] not in temp:
                    temp.append(nums1[i])
                i += 1
            elif nums1[i] > nums2[j]:
                if nums2[j] not in temp:
                    temp.append(nums2[j])
                j += 1
            elif nums1[i] == nums2[j]:
                if nums1[i] not in temp:
                    temp.append(nums1[i])
                i += 1
                j += 1
        while i < len(nums1):
            if nums1[i] not in temp:
                temp.append(nums1[i])
            i+=1
        while j < len(nums2):
            if nums2[j] not in temp:
                temp.append(nums2[j])
            j+=1
        return temp


obj = Solution()
nums1 = [1, 2, 2, 2, 3, 5 , 6 , 10]
nums2 = [2, 3, 4 , 5 , 5 , 5 , 7 , 8, 9]
ans = obj.Intersection(nums1, nums2)
print(ans)