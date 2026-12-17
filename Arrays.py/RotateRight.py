class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        if nums == " ":
            return 
        temp = [0]*n
        k = k % n
        for i in range(n):
            temp[(i+k)%n] = nums[i]
        for i in range(n):
            nums[i] = temp[i]
    
obj = Solution()
arr = [1 ,2 , 3 ,4]
ans = obj.rotate(arr, 2)    
print(arr)
        
            
       
        