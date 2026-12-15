class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        current = 1
        longest = 0

        if len(nums) == 0:
            return 0

        for i in range(1, len(nums)):
            if nums[i] - nums[i-1] == 1:
                current += 1
            elif nums[i] - nums[i-1] == 0:
                continue
            elif current < longest:
                current = 1
            else:
                longest = current
                current = 1
        if current > longest:
            longest = current
            
        return longest