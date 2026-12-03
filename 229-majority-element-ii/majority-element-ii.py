class Solution(object):
    def majorityElement(self, nums):
        hassh = {}
        result = []
        for i in nums:
            if i not in hassh:
                hassh[i] = 1
            else:
                hassh[i] += 1
        for i in nums:
            if hassh[i] > (len(nums) / 3):
                if i not in result:
                    result.append(i)

        return result
                
        