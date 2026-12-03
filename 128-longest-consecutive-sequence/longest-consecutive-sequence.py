class Solution(object):
    def longestConsecutive(self, nums):
        nums = set(nums)
        longest = 0
        
        for i in nums:
            if i - 1 not in nums:
                count = 1
                while i + count in nums:
                    count += 1

                longest = max(longest,count)
        return longest
        