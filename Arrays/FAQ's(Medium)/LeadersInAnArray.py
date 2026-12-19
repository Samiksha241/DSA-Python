class Solution():
    def LeaderElement(self, arr):
        n = len(arr)
        temp = list()
        n = len(arr)
        for i in range(n-1):
            IsLeader = True
            element = arr[i]
            for j in range(i+1,n):
                if element <= arr[j]:
                    IsLeader = False
                    break
            if IsLeader:
                temp.append(element)
        temp.append(arr[n-1])
        return temp


obj = Solution()
arr = [10, 5, 8, 3]
ans = obj.LeaderElement(arr)
print(ans)
