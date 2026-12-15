class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        newSet = set(nums)
        longest = 0 

        for n in nums:
            if n-1 not in newSet:
                next_num = n+1
                length = 1
                while next_num in newSet:
                    length += 1
                    next_num += 1
                longest = max(longest, length)
        return longest