class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)

        left = [1]*n
        right = [1]*n

        out = [1]*n

        prefix = 1
        for i in range(n):
            left[i] = prefix
            prefix = prefix*nums[i]
            
        suffix = 1
        for j in range(n-1, -1, -1):
            right[j] = suffix
            suffix = suffix*nums[j]
        
        for i in range(n):
            out[i] =  left[i]*right[i]

        return out